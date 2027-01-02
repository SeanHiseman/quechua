"""Check the place values and the two eleven-entry lists on Inkawasi UR271."""
import sqlite3
from collections import Counter, defaultdict
from itertools import pairwise, permutations
from math import factorial
from pathlib import Path

db = Path(__file__).resolve().parents[2] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
main, colour = {}, {}
children = defaultdict(list)
for i, n, level, parent, code in con.execute("""
    SELECT c.cord_id, cord_ordinal, cord_level, pendant_from, full_color
    FROM cord c JOIN khipu_main USING(khipu_id)
    JOIN ascher_cord_color a ON c.cord_id = a.cord_id AND a.pcord_flag = 0
    WHERE investigator_num = 'UR271' ORDER BY cord_ordinal"""):
    colour[i] = code
    if level == 1:
        main[n] = i
    else:
        children[parent].append(i)
assert len(main) == 32 and len(colour) == 92

knots = defaultdict(list)
for i, pos, kind, count, low, high in con.execute("""
    SELECT k.cord_id, start_pos, type_code, count(*),
           min(knot_value_type), max(knot_value_type)
    FROM knot k JOIN knot_cluster USING(cluster_id)
    JOIN cord c ON c.cord_id = k.cord_id JOIN khipu_main USING(khipu_id)
    GROUP BY k.cluster_id ORDER BY k.cord_id, start_pos, k.cluster_id"""):
    knots[i].append((pos, kind, count, low if low == high else None))

first = {n: children[main[n]][0] for n in range(6, 11)}
test = first[9]
print("Disputed cord", test, knots[test])
assert knots[test] == [(9, "S", 2, 100), (17, "S", 2, 100)]
by_count, by_position, local = Counter(), Counter(), Counter()
for i, clusters in knots.items():
    if i == test:
        continue
    for (x, t, a, u), (y, s, b, v) in pairwise(clusters):
        if t == s == "S" and u == 100 and v is not None and x and y and 0 < x < y:
            if a == b == 2:
                by_count[v] += 1
            if (x, y) == (9, 17):
                by_position[v] += 1
            if i in colour:
                local[v] += 1
print("Value per knot in second cluster by count, by position, on UR271",
      by_count, by_position, local)
assert by_count == {10: 163} and by_position == {10: 14}

value = {i: sum(n*v for _, _, n, v in knots[i]) for i in colour}
proposed = sum(cluster[2]*place for cluster, place in zip(knots[test], (100, 10)))
print("Reading by position", proposed)
below = {}
for n, i in first.items():
    j, = children[i]
    print(n, value[main[n]], colour[i], knots[i], value[i], colour[j], value[j],
          "branch sum", value[i] + value[j])
    below[n] = (proposed if i == test else value[i]) + value[j]
print("Revised branch sums", below)
assert value[main[9]] == 2 * value[main[10]] and below[9] == 2 * below[10]


def tree(i):
    yield i
    for j in children[i]:
        yield from tree(j)


for n in range(1, 6):
    print(n, [value[i] for i in tree(main[n])], "next row", value[main[n+5]])

single = []
for start in (11, 22):
    inner, tips, counts = [], [], []
    for n in range(start, start+11):
        cords = list(tree(main[n]))
        assert all(colour[i] in ("KB-W", "KB-NB") if children[i]
                   else colour[i] == "GG:YB" for i in cords)
        inner.append(sum(value[i] for i in cords if children[i]))
        tips.append(sum(value[i] for i in cords if not children[i]))
        counts.append(sum(not children[i] for i in cords))
    print(start, "inner", inner, "tips", tips, "tip counts", counts)
    assert counts == [1, 2, 1, 1, 2, 1, 1, 1, 1, 1, 1]
    single.append([v for v, c in zip(tips, counts) if c == 1])

left, right = single


def difference(row):
    return sum(abs(a-b) for a, b in zip(left, row))


observed = difference(right)
hits = sum(difference(row) <= observed for row in permutations(right))
print("Single tips", observed, "as close or closer", hits, "of", factorial(len(right)))
