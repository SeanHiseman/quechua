"""Follow the round-number groups on UR113 and UR058 in OKR 2.1.0."""
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, groupby, product
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
roots, children = defaultdict(dict), defaultdict(list)
pendants = []
obj, at, num = {}, {}, {}
for k, i, n, level, parent, position in con.execute("""
    SELECT investigator_num, cord_id, cord_ordinal, cord_level, pendant_from, attach_pos
    FROM cord JOIN khipu_main USING(khipu_id) ORDER BY cord_ordinal,cord_id"""):
    obj[i], at[i], num[i] = k, position, n
    if level == 1:
        pendants.append(i)
        if k in ("UR113", "UR058A", "UR058B"):
            roots[k][n] = i
    if level > 1:
        children[parent].append(i)
colour = dict(con.execute("""SELECT cord_id,full_color FROM ascher_cord_color
    WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
knots, directions, value = defaultdict(list), defaultdict(Counter), Counter()
for i, t, n, amount, pos, dirs in con.execute("""
    SELECT k.cord_id,group_concat(DISTINCT k.type_code),count(*),sum(k.knot_value_type),
           z.start_pos,group_concat(CASE WHEN k.type_code='S' THEN k.direction END,'')
    FROM knot k JOIN knot_cluster z ON k.cluster_id=z.cluster_id AND k.cord_id=z.cord_id
    GROUP BY k.cord_id,k.cluster_id ORDER BY z.start_pos,k.cluster_id"""):
    knots[i].append((t, n, amount, pos))
    directions[i].update(dirs or "")
    value[i] += amount

targets = [i for i in pendants if {10,20,30,40} <= {value[j] for j in children[i]}]
print("All four", [(obj[i], num[i]) for i in targets])
assert set(targets) == {roots["UR113"][n] for n in (150, 151)}
repeat = [(obj[i], num[i]) for i in pendants if {("W", 10), ("AB", 20)}
          <= {(colour.get(j), value[j]) for j in children[i]}]
print("White 10 and light brown 20", repeat)
assert repeat == [("UR113", n) for n in (150, 151, 154)]
print("Twisted light and reddish brown", [
    (n, num[j], colour[j], value[j]) for n, i in roots["UR113"].items()
    for j in children[i] if colour.get(j) in ("RB-AB", "AB-RB")])
for n in range(150, 158):
    i = roots["UR113"][n]
    print(n, value[i], [(colour.get(j), value[j]) for j in children[i]])
print("UR113 p150-161", sum(value[roots["UR113"][n]] for n in range(150, 162)))
print("Colour records for p154s4", list(con.execute(
    "SELECT full_color FROM ascher_cord_color WHERE cord_id=3024529")))

# Compare knot positions without assigning new values to isolated singles.
for k in ("UR058A", "UR058B"):
    pairs = []
    for i in roots[k].values():
        dark = [j for j in children[i] if colour.get(j) in ("KB-W", "LK-W") and knots[j]]
        grey = [j for j in children[i] if colour.get(j) in ("MG", "GA") and knots[j]]
        if len(dark) == len(grey) == 1:
            a, b = dark[0], grey[0]
            x, y = knots[a][0][3], knots[b][0][3]
            pairs.append((num[i], value[a], value[b], x, y))
            assert num[a] < num[b] and x < y and x+at[a] < y+at[b]
    print(k, "pairs, equal amounts", len(pairs), sum(a == b for _, a, b, _, _ in pairs))
    print(pairs)

# Two single-knot clusters followed by a single units knot.
def places(i):
    if len(knots[i]) != 3:
        return None
    (a, m, x, _), (b, n, y, _), (c, count, z, _) = knots[i]
    if (a == b == "S" and c in ("L", "E") and count == 1
            and 1 <= m <= 9 and 1 <= n <= 9 and 1 <= z <= 9):
        if (x, y) == (100*m, 10*n):
            return "hundreds then tens"
        if (x, y) == (10*m, 10*n):
            return "both tens"
        return "other"


def adjusted(i):
    if places(i) == "both tens":
        return value[i] + 90*knots[i][0][1]
    return value[i]


def family(i):
    yield i
    for j in children[i]:
        yield from family(j)


root = roots["UR058B"][45]
branch = set(family(root))
print("Cluster readings", Counter(places(i) for i in knots if places(i)))
subs = {j for items in children.values() for j in items}
print("Other subsidiaries", Counter(places(i) for i in knots
      if places(i) and i not in branch and i in subs))
for k in ("UR058A", "UR058B"):
    for inside in (True, False):
        selected = [i for i in obj if obj[i] == k and (i in branch) == inside]
        if selected:
            print(k, "p45B tree" if inside else "rest", sum((directions[i] for i in selected), Counter()))
for i in sorted(branch):
    print(i, at[i], colour.get(i), knots[i], value[i], adjusted(i), children[i])
assert [(i, value[i], adjusted(i)) for i in sorted(branch) if value[i] != adjusted(i)] == [
    (3025722, 91, 181), (3025725, 66, 336)]
upper, lower = children[root][:3], children[root][3:]
assert [at[i] for i in upper+lower] == [2.5]*3 + [5]*4
brown = [children[i][0] for i in upper]
white = [children[i][1] for i in upper]
grey = [children[i][0] for i in lower]
for read in (value.__getitem__, adjusted):
    totals = [sum(map(read, block)) for block in (brown, white, lower, grey)]
    print("Upper columns, lower parents, grey", totals)
    print("Lower with grey subtracted, ignored, added", [totals[2]+s*totals[3] for s in (-1, 0, 1)])
    if read is adjusted:
        assert totals == [354, 83, 345, 20]

# Keep grey amounts fixed and exchange the eight positive white and brown amounts within colour.
mb = [adjusted(i) for i in brown+lower if colour.get(i) == "MB" and value[i]]
w = [adjusted(i) for i in white+lower if colour.get(i) == "W" and value[i]]
for restricted in (False, True):
    trials = []
    for b, x in product(combinations(mb, 2), combinations(w, 2)):
        if restricted and (sum(v >= 100 for v in b) != 1 or sum(v < 10 for v in x) != 1):
            continue
        other = sum(mb+w) - sum(b+x) + sum(value[i] for i in grey)
        trials.append((sum(b) == 354, other == 365))
    print("Preserve digit counts", restricted, Counter(trials))

# Scan each same-position run. Require at least two positive contributing cords.
for read in (value.__getitem__, adjusted):
    found, count, sums = [], 0, 0
    for i in pendants:
        for pos, seq in groupby(children[i], key=at.get):
            row = list(seq)
            if len(row) < 2:
                continue
            count += 1
            sub = [j for h in row for j in children[h]]
            columns = defaultdict(list)
            for j in sub:
                if colour.get(j):
                    columns[colour[j]].append(j)
            totals = {sum(map(read, r)) for r in (row, sub, row+sub, *columns.values())
                      if sum(value[j] > 0 for j in r) >= 2}
            sums += len(totals)
            for v in totals & {354,365}:
                found.append((obj[i], num[i], pos, v))
    print("Runs, distinct totals within runs, hits", count, sums, found)
