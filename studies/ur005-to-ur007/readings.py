"""Test the repeated amounts on UR005 and the branches and short loop on UR006."""
import sqlite3
from collections import Counter, defaultdict
from itertools import pairwise, permutations
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
six, five = "KH0242", "KH0241"
main, groups, children = defaultdict(list), defaultdict(list), defaultdict(list)
num, notes = {}, {}
for k, i, n, level, parent, group, label, note in con.execute("""
    SELECT okr_num,cord_id,cord_ordinal,cord_level,pendant_from,cluster_id,
           cord_classification,cord_notes FROM cord JOIN khipu_main USING(khipu_id)
    ORDER BY khipu_id,cord_ordinal,cord_id"""):
    num[i], notes[i] = n, note
    if level == 1:
        main[k].append(i)
        if k == six and label != "M":
            groups[group, label].append(i)
    elif level > 1:
        children[parent].append(i)
colour = dict(con.execute("""SELECT cord_id,full_color FROM ascher_cord_color
    WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
value = Counter(dict(con.execute("SELECT cord_id,sum(knot_value_type) FROM knot GROUP BY cord_id")))


knots = defaultdict(list)
for i, typ, v, n, h, direction in con.execute("""
    SELECT k.cord_id,group_concat(DISTINCT type_code),sum(knot_value_type),count(*),
           start_pos,group_concat(DISTINCT direction)
    FROM knot k JOIN knot_cluster USING(cluster_id,cord_id)
    GROUP BY k.cord_id,k.cluster_id ORDER BY start_pos,k.cluster_id"""):
    knots[i].append((typ, v, n, h, direction))


def extra(i):
    row = knots[i]
    if (len(row) >= 2 and all(t == "S" for t, *_ in row[:-2])
            and all(t in ("L", "E") and n == 1 for t, v, n, *_ in row[-2:])):
        return row[-1][1]
    return 0


def windows():
    for r in main.values():
        for pos in range(len(r)-7):
            w = r[pos:pos+8]
            if all(value[i] > 0 and num[i] == num[w[0]]+j for j, i in enumerate(w)):
                yield w


left, right = main[five][:8], main[five][8:16]
for i, j in zip(left, right):
    print(num[i], knots[i], notes[i], num[j], knots[j], "extra", extra(i))
    assert value[i] - extra(i) == value[j]
    assert not children[i] and len(children[j]) == 1 and not knots[children[j][0]]
print("Totals", sum(value[i] for i in right), sum(map(extra, left)), sum(value[i] for i in left))
for low, high in [(4, 4.5), (10, 10.5), (15, 16.5), (20.5, 22.5)]:
    cells = [(h, v) for i in right for _, v, _, h, _ in knots[i] if low <= h <= high]
    print("Band", cells, sum(v for h, v in cells))

# All non-overlapping matches, counting each reading direction separately.
targets = defaultdict(list)
for w in windows():
    targets[tuple(value[i] for i in w)].append(w)
counts = Counter()
eligible = 0
for w in windows():
    if sum(extra(i) > 0 for i in w) < 2:
        continue
    eligible += 1
    base = tuple(value[i] - extra(i) for i in w)
    for key in (base, base[::-1]):
        for other in targets.get(key, []):
            if set(w).isdisjoint(other):
                counts[len(set(key))] += 1
                if len(set(key)) > 2:
                    print("Varied match", w, other, key)
                    assert w == left and other == right and key == base
print("Windows, eligible, matches by distinct amounts", sum(map(len, targets.values())), eligible, counts)
assert counts[7] == 1

# Only ties explicitly described in the UR007 cord notes. Each is the first
# subsidiary of the earlier pendant. Keep only ties bearing knots.
for n in (3, 7, 16, 19, 21, 24, 26, 29, 31, 34, 36, 38, 41, 44):
    a, b = main["KH0243"][n-1:n+1]
    tie = children[a][0]
    if value[tie]:
        print("UR007", n, notes[a], colour[a], colour[b], knots[a], knots[b],
              "upper", value[a]+value[b]-extra(a)-extra(b),
              "full", value[a]+value[b], "tie", value[tie])


def core(r):
    return [i for i in r if colour.get(i) != "VR" and not (
        colour.get(i) == "GG" and i not in value and not children[i])]


pairs = [(core(r), children[t[0]]) for (_, r), ((_, label), t) in pairwise(groups.items())
         if label in ("PA", "TPA")]
assert len(pairs) == 24 and all(len(r) == 20 for r, l in pairs)
types = "ABCD"*5 + "BCDA"
for n, ((r, l), role) in enumerate(zip(pairs, types), 1):
    print(n, role, "branches", [j+1 for j, i in enumerate(r) if children[i]],
          "moving field", value[r[16]], "ending", [value[i] for i in l[-3:]])
for start in range(17):
    classified = Counter()
    for (r, l), role in zip(pairs, types):
        if sum(bool(children[i]) for i in r[start:start+4]) >= 2:
            classified["BC" if role in "BC" else "AD"] += 1
    print("Four positions from", start+1, classified["BC"], classified["AD"])
branch_positions = [j+1 for r, l in pairs[4:] for j, i in enumerate(r) if children[i]]
print("Rows 5-24, all branching positions", Counter(branch_positions))
assert len(branch_positions) == 28 and set(branch_positions) == {13, 14, 15, 16}

# Do rows twelve apart share more exact entries than the other whole-block pairings?
for label, data in [("regular", [[value[i] for i in r] for r, l in pairs]),
                    ("loop", [[value[i] for i in l[:5]+l[-3:]] for r, l in pairs]),
                    ("branch", [[bool(children[i]) for i in r] for r, l in pairs])]:
    blocks = [data[i:i+4] for i in range(0, 24, 4)]
    for rotate in (False, True):
        if rotate:
            blocks[-1] = blocks[-1][-1:] + blocks[-1][:3]
        for order in permutations((4, 5, 6)):
            equal = sum(x == y for a, b in zip(blocks[:3], order)
                        for r, t in zip(a, blocks[b-1]) for x, y in zip(r, t))
            print(label, rotate, order, equal)

# Align the first five and last three entries. No branch amounts added.
for role in "ABCD":
    series = [[value[i] for i in l[:5]+l[-3:]] for (_, l), t in zip(pairs, types) if role == t]
    print(role, "increases", sum(x < y for a, b in pairwise(series) for x, y in zip(a, b)))
d = [l for (_, l), t in zip(pairs, types) if t == "D"]
for l in d:
    print("D", [value[i] for i in l], "sixth", knots[l[5]])
for i in d[-1]:
    print(i, knots[i], [knots[j] for j in children[i]])
print("Furthest loop cluster", max((k[3], i) for _, l in pairs for i in l for k in knots[i]))
previous = [value[i] for i in d[-2]]
short = [value[i] for i in d[-1]]
for amount in (0, 1):
    for split in (False, True):
        if split and not amount:
            continue
        proposed = short.copy()
        if split:
            proposed[2] -= amount
        allowed = []
        for pos in range(9):
            full = proposed[:pos] + [amount] + proposed[pos:]
            if all(a >= b for a, b in zip(previous, full)):
                allowed.append(pos+1)
        print("Insert", amount, "split", split, "possible positions", allowed)
