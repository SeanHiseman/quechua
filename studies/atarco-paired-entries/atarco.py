"""Compare UR028 and UR029, two linked khipus from Atarco. Python 3.11+."""
import csv
import sqlite3
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import permutations
from math import comb
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
main, children, totals_by_object = defaultdict(list), defaultdict(list), Counter()
num, colour, value, length, end, group = {}, {}, {}, {}, {}, {}
for k, i, n, level, parent, c, v, size, term, g in con.execute("""
    SELECT okr_num, c.cord_id, cord_ordinal, cord_level, pendant_from, full_color,
           (SELECT sum(knot_value_type) FROM knot WHERE cord_id=c.cord_id),
           cord_length, termination, c.cluster_id
    FROM cord c JOIN khipu_main USING(khipu_id)
    LEFT JOIN ascher_cord_color a ON a.cord_id=c.cord_id AND a.pcord_flag=0
    WHERE okr_num IN ('KH0263','KH0264') AND cord_classification!='M'
    ORDER BY cord_level,cord_ordinal,c.cord_id"""):
    assert i not in num
    num[i], colour[i], value[i], length[i], end[i], group[i] = n, c, v or 0, size, term, g
    totals_by_object[k] += value[i]
    if level == 1:
        main[k].append(i)
    else:
        children[parent].append(i)

summary, left = main["KH0263"][:4], main["KH0263"][4:]
paired = main["KH0264"]
assert [colour[i] for i in left] == (["AB"]*5 + ["MB"]*5)*7
assert [colour[i] for i in paired] == ["AB"]*35
assert list(Counter(group[i] for i in paired).values()) == [5]*7
# Expand each five-pendant group to five AB values followed by five MB values.
right = []
for start in range(0, 35, 5):
    row = paired[start:start+5]
    right.extend([[i] for i in row])
    right.extend([[j for j in children[i] if colour[j] == "MB"] for i in row])
assert all(right) and sum(map(len, right)) == 71
assert all([colour[j] for j in children[i]] in ([], ["KB"]) for i in left)
x = [value[i] for i in left]
y = [sum(value[j] for j in cell) for cell in right]
marked = [bool(children[i]) for i in left]


def compare_orders(target, hidden):
    orders = list(permutations(range(7)))
    for swap in (False, True):
        scores = Counter()
        for p in permutations(range(5)):
            cols = [b+j for b in ((5, 0) if swap else (0, 5)) for j in p]
            weights = [[sum(x[a+u] == target[b+v] for u, v in enumerate(cols)
                            if not hidden[a+u]) for b in range(0, 70, 10)]
                       for a in range(0, 70, 10)]
            scores.update(sum(w[r] for w, r in zip(weights, order)) for order in orders)
        top = sorted(scores.items(), reverse=True)[:2]
        print("Swap colours", swap, "orders", sum(scores.values()), "top scores and counts", top)
        if not swap:
            direct = sum(a == b for a, b, m in zip(x, target, hidden) if not m)
            assert top[0] == (direct, 1)
        else:
            assert max(scores) < direct


print("Raw values including the zero code at p25")
compare_orders(y, [False]*70)
print("Hide all positions carrying dark branches")
compare_orders(y, marked)
alternative = y.copy()
alternative[5] = value[right[5][0]]  # only the first MB child at UR029 p1
alternative[10] = 0                 # leave UR029 p6 blank as in Urton's total
print("Hide the same positions and change the two UR029 readings")
compare_orders(alternative, marked)

with (here / "atarco.csv").open("w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow("block slot colour p28 id28 raw28 KB_id KB_cm KB_end KB_value p29 ids29 value29 delta".split())
    for a, (i, cell) in enumerate(zip(left, right)):
        kb = [(j, length[j], end[j], value[j]) for j in children[i]]
        block, slot = a//10, a%5
        out.writerow([block+1, slot+1, colour[i], num[i], i, x[a], *(kb[0] if kb else [""]*4),
                      block*5+slot+1, "+".join(map(str, cell)), y[a],
                      "" if num[i] == 25 else y[a]-x[a]])

known = [a for a, i in enumerate(left) if num[i] != 25]
for flag in (True, False):
    print("Dark branch", flag, Counter(y[a]-x[a] for a in known if marked[a] == flag))
assert [y[a]-x[a] for a in known if marked[a]] == [1]*11
# Exact fractions under two hypothetical ways of moving branches within groups.
for match_value in (False, True):
    strata = defaultdict(list)
    for a in known:
        strata[a//5, x[a] if match_value else None].append(a)
    chance = Fraction(1)
    for cells in strata.values():
        m = sum(marked[a] for a in cells)
        hits = sum(y[a]-x[a] == 1 for a in cells)
        chance *= Fraction(comb(hits, m), comb(len(cells), m))
    print("Same five and same starting amount" if match_value else "Same five", chance)

for a, i in enumerate(left):
    if num[i] in (25, 67):
        print("UR028", num[i], "UR029 amount", y[a], "knot", con.execute(
            "SELECT type_code, direction, knot_value_type FROM knot WHERE cord_id=?", (i,)).fetchall())
print("UR028 detail knots", Counter((typ, direction) for i in left for typ, direction in
      con.execute("SELECT type_code,direction FROM knot WHERE cord_id=?", (i,))))
print("UR028 total", value[summary[0]], "subtotals",
      [(value[i], value[children[i][0]]) for i in summary[1:]])
for readings in ({}, {25: 4}, {25: 4, 67: 2}):
    totals = [tuple(sum(readings.get(num[i], value[i]) for i in section if colour[i] == c)
                    for c in ("AB", "MB")) for section in (left[:30], left[30:50], left[50:])]
    print("UR028 overrides", readings, totals, sum(map(sum, totals)))
print("UR029 comparable", sum(y), "all levels", totals_by_object["KH0264"])
