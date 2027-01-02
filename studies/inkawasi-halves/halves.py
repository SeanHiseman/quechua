"""Test a half-unit reading of low figure eights in the Inkawasi accounts."""
import csv
import sqlite3
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb, inf
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
main = defaultdict(dict)
groups = defaultdict(lambda: defaultdict(list))
child, num, end = {}, {}, {}
for k, g, i, p, level, parent, term in con.execute("""
    SELECT investigator_num, cluster_id, cord_id, cord_ordinal, cord_level,
           pendant_from, termination FROM cord JOIN khipu_main USING(khipu_id)
    WHERE investigator_num IN ('UR266','UR269','UR270','UR273A','UR273B',
                               'UR274A','UR274B','UR275','UR277','UR278')
    ORDER BY cord_ordinal, cord_id"""):
    num[i], end[i] = p, term
    if level == 1:
        main[k][p] = i
        groups[k][g].append(i)
    elif level == 2 and p == 1:
        child[parent] = i

raw, units = Counter(), defaultdict(list)
for i, pos, kind, value in con.execute("""
    SELECT k.cord_id, start_pos, type_code, knot_value_type
    FROM knot k JOIN knot_cluster USING(cluster_id) ORDER BY start_pos, knot_id"""):
    if i in num:
        raw[i] += value
        if kind in ("L", "E"):
            units[i].append((pos, kind, value))


def long_starts(row):
    return [units[i][0][0] for i in row if units[i] and units[i][0][1] == "L"]


# Main and attached cords have separate units positions. For summaries with
# only one amount per field use the five nearest pendants with long knots.
level = {}
for k, cords in main.items():
    if k in ("UR270", "UR278", "UR277"):
        for row in groups[k].values():
            for band in (row, [child[i] for i in row if i in child]):
                starts = long_starts(band)
                if starts:
                    level.update(dict.fromkeys(band, median(starts)))
    else:
        anchors = [i for i in cords.values() if long_starts([i])]
        for p, i in cords.items():
            near = sorted(anchors, key=lambda j: (abs(num[j]-p), num[j]))[:5]
            level[i] = median(long_starts(near))


def parts(i, height=2.5, gap=10):
    """Return whole amount and number of candidate marks, before valuing them."""
    whole, marks = raw[i], 0
    previous = None
    for pos, kind, value in units[i]:
        if previous is not None and pos-previous > gap:
            # Keep the last accepted position as reference for the entire tail.
            whole -= value
            continue
        if kind == "E" and (previous is not None or pos-level[i] >= height):
            whole -= 1
            marks += 1
        previous = pos
    return whole, marks


def amount(i):
    whole, marks = parts(i)
    return whole + marks/2


def total(row):
    return sum(map(amount, row))


def span(k, start, width=9):
    return [main[k][p] for p in range(start, start+width)]


# Follow the earlier alignment by physical pendant number, including failures.
links = [(1, 32, 52, 29, 57), (18, 39, 62, 37, 69), (27, 42, 66, 40, 73),
         (36, 45, 69, 44, 77), (46, 49, 72, 48, 82), (55, 52, 75, 51, 85)]
for start, a, b, c, d in links:
    row = span("UR270", start)
    sub = [child[i] for i in row]
    targets = [main[k][p] for k, p in zip(("UR274A", "UR274B", "UR273A", "UR273B"), (a, b, c, d))]
    print("UR270", start, "attachment terms", list(map(amount, sub)), "raw", sum(raw[i] for i in sub),
          "A, B", total(sub), total(row), "UR274 and UR273", [amount(i) if raw[i] else None for i in targets])

rows = [r for r in groups["UR278"].values() if len(r) == 9]
book = list(main["UR266"].values())
assert len(rows) == 26


def scan(height=2.5, gap=10):
    # Every nonconstant equality a + b*x = c + d*x has one possible solution.
    fixed, hits = set(), defaultdict(set)
    targets = {parts(i, height, gap) for i in book}
    for row in rows:
        p = num[row[0]]
        a, b = map(sum, zip(*(parts(i, height, gap) for i in row)))
        for c, d in targets:
            if (a, b) == (c, d):
                fixed.add(p)
            elif b != d:
                x = Fraction(c-a, b-d)
                if 0 <= x <= 1:
                    hits[x].add(p)
    print("Height, gap", height, gap, "constant", sorted(fixed),
          "additional", {str(x): sorted(s-fixed) for x, s in sorted(hits.items()) if s-fixed})
    return {x: len(s | fixed) for x, s in hits.items()}


scores = scan()
for h, g in [(2, 10), (3, 10), (inf, 10), (2.5, inf)]:
    scan(h, g)

with (here / "rows.csv").open("w", encoding="utf-8", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow("UR278_start,broken_pendants,raw_sum,whole,marks,proposed_sum,raw_UR266,UR266,UR275".split(","))
    for r in rows:
        a, b = map(sum, zip(*map(parts, r)))
        v = sum(raw[i] for i in r)
        out.writerow([num[r[0]], sum(end[i] == "B" for i in r), v, a, b, total(r),
                      " ".join(str(num[i]) for i in book if raw[i] == v),
                      *[" ".join(str(p) for p, i in main[k].items() if amount(i) == total(r))
                        for k in ("UR266", "UR275")]])

cells = []
pattern = Counter()
placements = best = 1
for p, q in [(1, 180), (18, 196), (27, 205), (46, 214), (55, 223), (64, 232)]:
    r = span("UR270", p)
    s = span("UR278", q)
    print("UR270 minus UR278", p, q, [amount(i)+amount(child[i])-amount(j) for i, j in zip(r, s)])
    complete = [(i, child[i], j) for i, j in zip(r, s) if "B" not in (end[i], end[child[i]], end[j])]
    cells.extend(complete)
    # Keep the number of odd counts in each row fixed. Maximum overlap
    # requires the smaller set of marked positions to fall inside the larger.
    bits = [((parts(i)[1]+parts(c)[1]) % 2, parts(j)[1] % 2) for i, c, j in complete]
    pattern.update(bits)
    left, right = map(sum, zip(*bits))
    assert bits.count((1, 1)) == min(left, right)
    placements *= comb(len(bits), right)
    best *= comb(left, right) if left >= right else comb(len(bits)-left, right-left)
print("Odd marks on detail and summary", pattern, "maximal overlaps", best, "of", placements)

# Compare the same alternative readings across three different tests.
for label, value in [("catalogue", lambda i: raw[i]), ("halves", amount),
                     ("no distant knots", lambda i: sum(parts(i))),
                     ("ignore marked", lambda i: parts(i)[0]),
                     ("ignore repeats", lambda i: parts(i, height=inf)[0])]:
    targets = set(map(value, book))
    matches = [num[r[0]] for r in rows if sum(map(value, r)) in targets]
    a_hits = sum(sum(value(child[i]) for i in span("UR270", p)) == value(main["UR274A"][a])
                 for p, a, *_ in links[:5])
    exact = sum(value(i)+value(c) == value(j) for i, c, j in cells)
    print(label, "UR266", len(matches), matches, "UR274A", a_hits, "cells", exact, "/", len(cells))

# Use only the six complete pairs to find the parallel row.
pair = span("UR270", 64)
known = {j: amount(i)+amount(child[i]) for j, i in enumerate(pair)
         if end[i] != "B" and end[child[i]] != "B"}
matches = [(sum(amount(r[j]) == v for j, v in known.items()), num[r[0]]) for r in rows]
print("Six complete pairs", sorted(matches, reverse=True))
parallel = span("UR278", 232)
restored = {}
for i, j in zip(pair, parallel):
    a = child[i]
    for missing, other in ((i, a), (a, i)):
        if end[missing] == "B":
            restored[missing] = amount(j)-amount(other)
    print("UR270", num[i], i, a, "UR278", num[j], j, "values",
          restored.get(i, amount(i)), restored.get(a, amount(a)), amount(j), "unit knots", units[i], units[a], units[j])

parents = sum(restored.get(i, amount(i)) for i in pair)
subs = sum(restored.get(child[i], amount(child[i])) for i in pair)
assert len(known) == 6 and [p for score, p in matches if score == 6] == [232]
assert subs == amount(main["UR273A"][54]) == 324.5
assert parents == amount(main["UR273B"][88]) == 1180.5
assert parents+subs == total(parallel) == amount(main["UR266"][127]) == amount(main["UR275"][103]) == 1505
assert scores == {0: 12, Fraction(1, 2): 15, Fraction(3, 4): 12}
assert [restored[i] for i in (pair[1], child[pair[2]], pair[5])] == [193.5, 21.5, 161]
assert len(cells) == 42 and total(span("UR278", 196)) == 1939
early = span("UR278", 10)
assert total(early) == 1506 and all(amount(i) != amount(j) for i, j in zip(early, parallel))
assert total(span("UR277", 76, 11)) == amount(main["UR277"][53]) == 307.5
assert amount(main["UR266"][113])-amount(child[main["UR266"][113]]) == amount(main["UR275"][91]) == 1779.5
for k, positions in [("UR266", [109, 113, 124, 127]), ("UR275", [90, 91, 94, 97, 103, 104, 105]),
                     ("UR269", [144]), ("UR273A", [33, 40, 54, 57]), ("UR273B", [88, 91])]:
    for p in positions:
        i = main[k][p]
        print(k, p, "raw", raw[i], "units", units[i], "reference", level[i], "reading", amount(i))
i = main["UR270"][73]
print("UR270 p73 with first attachment", amount(i)+amount(child[i]), "next UR278 row", total(span("UR278", 241)))
for p, start, size in [(51, 56, 12), (52, 68, 8), (53, 76, 11), (54, 87, 10), (55, 97, 5)]:
    r = span("UR277", start, size)
    print("UR277", p, amount(main["UR277"][p]), "detail", total(r), "broken", sum(end[i] == "B" for i in r))
