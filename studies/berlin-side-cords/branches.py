"""Test the correspondence between AS175 sections and the proposed 445 subtotal."""
import csv
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
groups = defaultdict(lambda: defaultdict(list))
kids = defaultdict(list)
num, end, size = {}, {}, {}
for k, g, i, n, level, parent, e, length in con.execute("""
    SELECT okr_num, cluster_id, cord_id, cord_ordinal, cord_level, pendant_from,
           termination, cord_length FROM cord JOIN khipu_main USING(khipu_id)
    ORDER BY cord_ordinal, cord_id"""):
    num[i], end[i], size[i] = n, e, length
    if level == 1:
        groups[k][g].append(i)
    elif level > 1:
        kids[parent].append(i)
value = Counter(dict(con.execute("SELECT cord_id,sum(knot_value_type) FROM knot GROUP BY cord_id")))
colour = dict(con.execute("""SELECT cord_id,full_color FROM ascher_cord_color
                            WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
as175 = list(groups["KH0192"].values())
assert list(map(len, as175)) == [4]+[5]*44
as175[0].insert(0, None)
opening, summary, final = as175[:21], as175[21:24], as175[24:]
u232 = [r[:3]+r[4:] for r in groups["KH0469"].values()]
assert list(map(len, u232)) == [5]*18+[4, 5, 5]
u232[18].append(None)
p = [i for g in groups["KH0470"].values() for i in g]
assert len(p) == 126
u233 = [p[j:j+2]+p[j+3:j+6] for j in range(0, 126, 6)]


def branches(i):
    for child in kids[i]:
        yield child
        yield from branches(child)


def extra(row):
    return sum(len(list(branches(i)))-1 for i in row[:2] if i is not None)


def positions(seq):
    return [j for j, x in enumerate(seq, 1) if x]


a, b = [[int(extra(r) > 0) for r in rows] for rows in (opening, final)]
print("Extra branches", positions(a), positions(b))
for start in (0, 3):
    blocks = [b[j:j+3] for j in range(start, 21, 3)]
    scores = Counter(sum(x*y for x, y in zip(a[start:], sum(order, [])))
                     for order in permutations(blocks))
    print("Permute sets from row", start+1, scores)
print("Overlap by shift", [sum(x*y for x, y in zip(a, b[j:]+b[:j])) for j in range(21)])

# Direct child and grandchild of a main pendant, in attachment order.
edges = defaultdict(set)
for k, gs in groups.items():
    for row in gs.values():
        for i in row:
            for j in kids[i]:
                for h in kids[j]:
                    x, y = value[j], value[h]
                    if x > 0 and y > 0 and x != y:
                        edges[k, x, y].add(num[i])
reverse = [(k, x, y, edges[k, x, y], edges[k, y, x])
           for k, x, y in edges if x < y and (k, y, x) in edges]
print("Reversed pairs", len(reverse), "two digits or more", [r for r in reverse if r[1] >= 10])

# Each small record has zero or one direct child on field 1 of each aligned row.
def marks(rows, test):
    assert all(len(kids[r[0]]) <= 1 for r in rows)
    return [int(any(test(i) for i in kids[r[0]])) for r in rows]


def root_field(row):
    return next((j for j, root in enumerate(row, 1)
                 if any(colour.get(i) == "KB:W" for i in branches(root))), 0)


def broken(i):
    return end[i] == "B"


left, right = marks(u233, broken), marks(u232, broken)
actual = [root_field(r) for r in final]
rule = (0, 2, 1)  # two broken children -> field 1, one -> field 2
predicted = [rule[x+y] for x, y in zip(left, right)]
for role in range(3):
    print("Position", role+1, "predicted", predicted[role::3], "observed", actual[role::3])
for label, test in [("broken", broken), ("any", lambda i: True),
                    ("KB", lambda i: colour.get(i) == "KB"), ("positive remnant", lambda i: broken(i) and size[i] > 0)]:
    counts = [x+y for x, y in zip(marks(u233, test), marks(u232, test))]
    print(label, "mismatched first or middle rows",
          [j for j, (n, t) in enumerate(zip(counts, actual), 1) if j%3 and rule[n] != t])

# Move one record at a time. Keep the three rows together and their roles fixed.
for d, name in enumerate(("UR233", "UR232", "AS175")):
    scores = Counter()
    for order in permutations(range(7)):
        arrays = [left, right, actual]
        arrays[d] = [arrays[d][3*j+pos] for j in order for pos in range(3)]
        pairs = [(x+y, t) for j, (x, y, t) in enumerate(zip(*arrays), 1) if j%3]
        score = sum(rule[n] == t for n, t in pairs)
        refit = all(len({t for x, t in pairs if x == n}) <= 1 for n in range(3))
        scores[score, refit] += 1
    print(name, "perfect", scores[14, True], "any deterministic rule",
          sum(n for (_, ok), n in scores.items() if ok))

# Try deleting subsets of positive entries, using only fully recorded columns.
for role in range(3):
    for j, ids in enumerate(zip(*u232[role::3])):
        if any(i is None or end[i] == "B" for i in ids):
            continue
        goal = value[summary[role][j]]
        vals = [value[i] for i in ids]
        candidates = [role+1+3*n for n, v in enumerate(vals) if v]
        omit = [s for m in range(1, len(candidates)+1) for s in combinations(candidates, m)
                if sum(vals)-sum(value[u232[r-1][j]] for r in s) == goal]
        if j == 2 or omit:
            print("Group, field, sum, target, omissions", role+22, j+1, sum(vals), goal, omit)
    for name, flag in (("UR232", right), ("AS175 field 1", actual)):
        print("Group", role+22, "field 3 after excluding", name,
              sum(value[u232[i][2]] for i in range(role, 21, 3) if flag[i] != 1))

# Can either version of each middle entry supply the summary?
x, y = final[1::3], u232[1::3]
target = [value[i] for i in summary[1]]
choices = list(product((0, 1), repeat=7))
totals = [[sum(value[(x, y)[v][j][k]] for j, v in enumerate(seq)) for k in range(5)]
          for seq in choices]
print("Group 23 targets", target)
print("Selections per field", [col.count(t) for col, t in zip(zip(*totals), target)])
print("Rows giving field 2", [t for t in totals if t[1] == target[1]])
print("Closest field 3", sorted(set(t[2] for t in totals), key=lambda v: abs(v-target[2]))[:4])
assert num[x[-1][2]] == 217 and end[x[-1][2]] == "B"
for i in (summary[1][2], x[-1][2], y[-1][2], u232[20][2]):
    print("Pendant", num[i], size[i], list(con.execute("""
        SELECT start_pos, count(*), sum(knot_value_type) FROM knot JOIN knot_cluster USING(cluster_id)
        WHERE knot.cord_id=? GROUP BY cluster_id ORDER BY start_pos""", (i,))))

with (here/"rows.csv").open("w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["row", "opening_extra", "final_extra", "final_KB_W", "KB_W_end",
                  "UR233_broken", "UR232_broken", "predicted_field", "observed_field"] +
                 [f"{name}_{j}" for name in ("opening", "final", "UR233", "UR232") for j in range(1, 6)])
    for j, (r, s, t, u) in enumerate(zip(opening, final, u233, u232, strict=True), 1):
        dark = [i for root in s for i in branches(root) if colour.get(i) == "KB:W"]
        assert len(dark) == extra(s) <= 1
        out.writerow([j, extra(r) if j > 1 else None, extra(s),
                      value[dark[0]] if dark else None, end[dark[0]] if dark else None,
                      left[j-1], right[j-1], predicted[j-1], actual[j-1]] +
                     [value[i] if i else None for i in r+s+t+u])
