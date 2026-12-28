"""Test the Atarco rule and the three-row summaries on AS175 and UR232."""
import csv
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
main, children = defaultdict(list), defaultdict(list)
num, colour, end, length, cluster = {}, {}, {}, {}, {}
for k, i, n, level, parent, c, term, size, group in con.execute("""
    SELECT okr_num, c.cord_id, cord_ordinal, cord_level, pendant_from, a.colour,
           termination, cord_length, c.cluster_id
    FROM cord c JOIN khipu_main USING(khipu_id)
    LEFT JOIN (SELECT cord_id, full_color AS colour FROM ascher_cord_color
               WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1) a USING(cord_id)
    ORDER BY cord_ordinal, c.cord_id"""):
    num[i], colour[i], end[i], length[i], cluster[i] = n, c, term, size, group
    if level == 1:
        main[k].append(i)
    elif level > 1:
        children[parent].append(i)
value = Counter(dict(con.execute("SELECT cord_id,sum(knot_value_type) FROM knot GROUP BY cord_id")))


def dark(i):
    return len(children[i]) == 1 and colour[children[i][0]] == "KB" and not children[children[i][0]]


# Ten consecutive main pendants in the Atarco format, one or more dark branches.
for k, pendants in main.items():
    for j in range(len(pendants)-9):
        w = pendants[j:j+10]
        if ([colour[i] for i in w] == ["AB"]*5 + ["MB"]*5 and any(map(dark, w))
                and all(num[i] == num[w[0]]+p for p, i in enumerate(w))):
            print("Atarco pattern", k, num[w[0]])


def rows(k):
    groups = defaultdict(list)
    for i in main[k]:
        groups[cluster[i]].append(i)
    return list(groups.values())


as175 = rows("KH0192")
assert list(map(len, as175)) == [4] + [5]*44
as175[0].insert(0, None)
summary = [[value[i] for i in row] for row in as175[21:24]]
detail = as175[24:]
u232 = [r[:3]+r[4:] for r in rows("KH0469")]
assert list(map(len, u232)) == [5]*18 + [4, 5, 5]
u232[18].append(None)
p = main["KH0470"]
u233 = [p[i:i+2]+p[i+3:i+6] for i in range(0, 126, 6)]
assert all(value[r[3]] == 0 for r in rows("KH0469")) and all(value[i] == 0 for i in p[2::6])

with (here / "pairs.csv").open("w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow("object row field pendant value end KB_cm KB_value parallel pendant2 value2 end2 parallel_minus_value".split())
    for name, a, other, b in [("UR233", u233, "AS175", as175[:21]),
                              ("UR232", u232, "AS175", detail),
                              ("UR122", [main["KH0362"][:18]], "AS038", [main["KH0049"][18:36]])]:
        diffs = Counter()
        for n, (r, t) in enumerate(zip(a, b, strict=True), 1):
            for j, (i, h) in enumerate(zip(r, t, strict=True), 1):
                if i is None or h is None:
                    continue
                d = value[h] - value[i]
                kb = children[i][0] if dark(i) else None
                if kb and "B" not in (end[i], end[h]):
                    diffs[d] += 1
                out.writerow([name, n, j, num[i], value[i], end[i], length.get(kb),
                              value[kb] if kb else "", other, num[h], value[h], end[h], d])
        print(name, "unbroken main cords with KB", diffs)

# Test all two-field directions within a fixed triplet position.
middle = rises = falls = wrong_middle = 0
for label, left, right in [("UR233", as175[:21], u233), ("UR232", detail, u232)]:
    patterns = Counter()
    for n, (a, b) in enumerate(zip(left, right)):
        d = [value[j]-value[i] if i and j else 0 for i, j in zip(a, b)]
        for j, k in combinations(range(5), 2):
            if d[j] and d[k]:
                patterns[n%3+1, j+1, k+1, d[j] > 0, d[k] > 0] += 1
        if label == "UR232":
            match = d[1] < 0 < d[2]
            if match:
                middle |= 1 << n
            # Never use a damaged comparison to break a tie.
            if all(end[i] != "B" for i in a[1:3]+b[1:3]):
                if not match:
                    wrong_middle |= 1 << n
                if d[1] > 0:
                    rises |= 1 << n
                if d[1] < 0:
                    falls |= 1 << n
    print(label, "top sign patterns (row type, fields, positive?)", patterns.most_common(2))

for h, targets in enumerate(summary):
    for j, target in enumerate(targets):
        a, b = [r[j] for r in detail[h::3]], [r[j] for r in u232[h::3]]
        gap = target - sum(value[i] for i in a)
        print("Row", h+22, "field", j+1, "target", target, "AS175", target-gap,
              "UR232", sum(value[i] for i in b) if all(b) else "incomplete")
        for i, k in zip(a, b):
            if end[i] == "B" or (gap and k and value[i]+gap == value[k]):
                print("  AS175", num[i], end[i], length[i], "cm", value[i],
                      "implied", value[i]+gap, "UR232", num[k], value[k])


# Score any choice of seven rows against each of the three summaries.
# A gap or an unknotted broken cord invalidates that subtotal.
def scores(ids, exclude_broken=False):
    columns = list(zip(*(u232[i] for i in ids)))
    totals = [sum(value[i] for i in column) if all(column) and not
              any(end[i] == "B" and (exclude_broken or value[i] == 0) for i in column)
              else None for column in columns]
    return tuple(sum(x == y for x, y in zip(totals, t)) for t in summary)


# Preserve the three rows in each set, then allow arbitrary sets of seven.
for strict in (False, True):
    table = {p: scores([3*i+j for i, j in enumerate(p)], strict) for p in product(range(3), repeat=7)}
    recorded = sum(table[(j,)*7][j] for j in range(3))
    hist = Counter(table[a][0]+table[b][1]+table[c][2]
                   for a, b, c in (zip(*order) for order in product(permutations(range(3)), repeat=7)))
    print("Exclude all broken", strict, "recorded", recorded, "triplet distribution", hist)

    # A bit per row. Skip pairs of disjoint sevens that cannot reach the recorded score.
    by_set = {sum(1 << i for i in r): scores(r, strict) for r in combinations(range(21), 7)}
    max_last = max(s[2] for s in by_set.values())
    seconds = {x: [(m, s[1]) for m, s in by_set.items() if x+s[1]+max_last >= recorded]
               for x in set(s[0] for s in by_set.values())}
    hits = Counter()
    for a, (x, _, _) in by_set.items():
        for b, y in seconds[x]:
            if a & b:
                continue
            c = ((1 << 21)-1) ^ a ^ b
            score = x+y+by_set[c][2]
            if score >= recorded:
                hits[score] += 1
                if b == middle:
                    hits["middle only"] += 1
                if not (a & rises or b & wrong_middle or c & falls):
                    hits["intact signs"] += 1
                    assert all(m == sum(1 << i for i in range(j, 21, 3))
                               for j, m in enumerate((a, b, c)))
    print("Unrestricted at least as good as recorded", hits)
    assert hits["intact signs"] == 1
