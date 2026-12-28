"""Read UR006's four-row groups and search for parallel loop records in OKR 2.1.0."""
import sqlite3
from collections import Counter, defaultdict
from itertools import pairwise, permutations, product
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
six, third = "KH0242", "KH0257"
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


def family(i):
    yield i
    for j in children[i]:
        yield from family(j)


def core(r):
    return [i for i in r if colour.get(i) != "VR" and not (
        colour.get(i) == "GG" and i not in value and not children[i])]


def amounts(r):
    return sum(value[i] for i in r), sum(value[j] for i in r for j in family(i) if i != j)


# Compare a loop's first and third entries with a regular field and the loop's penultimate entry.
pairs = [(r, children[t[0]]) for (_, r), ((_, label), t) in pairwise(groups.items())
         if label in ("PA", "TPA")]
assert len(pairs) == 24 and all(len(core(r)) == 20 for r, _ in pairs)
rows = [core(r) for r, _ in pairs]
loops = [l for _, l in pairs]
for start in range(0, 24, 4):
    data = [(value[l[0]], value[l[2]], value[r[17]], value[l[-2]])
            for r, l in zip(rows[start:start+4], loops[start:start+4])]
    first, third_value, regular, end = zip(*data)
    d = first.index(max(first))
    b, c, a = sorted(set(range(4)) - {d}, key=third_value.__getitem__)
    assert first.count(first[d]) == 1 and third_value[b] < third_value[c] < third_value[a]
    assert regular[a] < regular[b] < regular[d] <= regular[c]
    assert end[c] < end[b] < min(end[a], end[d])
    print("Rows from", start+1, "".join("ABCD"[(a,b,c,d).index(i)] for i in range(4)), data)


# Ranks within each column of four. Ties contribute zero to the pairwise difference.
def ranks(matrix):
    return [[sum((x > y) - (x < y) for y in column) for x, column in zip(row, zip(*matrix))]
            for row in matrix]


def order_scores(train, test):
    return sorted(((sum(x*y for block in train for j, k in enumerate(order)
                        for x, y in zip(block[k], test[j])), "".join("ABCD"[k] for k in order))
                   for order in permutations(range(4))), reverse=True)


for include_children in (False, True):
    for label, cords in [("regular", rows), ("loop", [l[:5]+l[-3:] for l in loops]),
                         ("loop start", [l[:5] for l in loops]),
                         ("without field 18", [r[:17]+r[18:] for r in rows])]:
        matrix = [[sum(value[j] for j in family(i)) if include_children else value[i] for i in r]
                  for r in cords]
        blocks = [ranks(matrix[n:n+4]) for n in range(0, 24, 4)]
        cross = [order_scores(blocks[:n]+blocks[n+1:5], blocks[n])[:2] for n in range(5)]
        print(label, "children", include_children, "first five", cross,
              "last", order_scores(blocks[:5], blocks[5])[:3])


# Positive entries only. Reverse the main cord for the second pass, keeping children in order.
def positive(r):
    return [(value[j], num[i], j) for i in r for j in family(i) if value[j] > 0]


patterns = [tuple(v for v, _, _ in positive(l)) for l in loops]
hits = []
for k, r in main.items():
    if k == six:
        continue
    for sign in (1, -1):
        stream = positive(r[::sign])
        data = tuple(v for v, _, _ in stream)
        exact = [any(data[i:i+len(p)] == p for i in range(len(data)-len(p)+1)) for p in patterns]
        for n in range(len(patterns)-3):
            if sum(exact[n:n+4]) < 2:  # At most two substitutions across four separate runs.
                continue
            options = []
            for p in patterns[n:n+4]:
                candidates = []
                for i in range(len(data)-len(p)+1):
                    bad = [j for j, x in enumerate(p) if x != data[i+j]]
                    if len(bad) <= 2:
                        candidates.append((i, i+len(p), bad))
                options.append(candidates)
            for match in product(*options):
                if sum(len(bad) for _, _, bad in match) > 2:
                    continue
                if any(a[1] > b[0] for a, b in pairwise(sorted(match))):
                    continue
                spans = [(stream[a][1], stream[b-1][1]) for a, b, _ in match]
                errors = [(stream[a+j], patterns[n+t][j])
                          for t, (a, _, bad) in enumerate(match) for j in bad]
                hits.append((k, sign, n+1, spans, errors))
print("Other objects", len(main)-1, "all matches", hits)
assert hits == [(third, 1, 13, [(28,36), (57,61), (86,91), (122,130)], [((11,125,3002902),1)])]

def span(k, lo, hi):
    return [i for i in main[k] if lo <= num[i] <= hi]


spans = hits[0][3]
for n, (lo, hi) in enumerate(spans, 13):
    print("Loop", n, patterns[n-1], amounts(loops[n-1]), lo, hi, amounts(span(third, lo, hi)))
print("Questioned knot", notes[3002902])

# Compare the amounts left after removing the loop sequences. Keep all colours and the insert.
outside = [i for i in main[third] if not any(lo <= num[i] <= hi for lo, hi in spans)]
controls = []
loop_cords = {r[0] for (_, label), r in groups.items() if label in ("PA", "TPA")}
for n in range(21):
    r = span(six, num[pairs[n][0][0]], num[pairs[n+3][0][-1]])
    controls.append(amounts([i for i in r if i not in loop_cords]))
print("Regular candidates", controls)
print("UR021 outside", amounts(outside))
assert amounts(outside) == (225, 31) and controls[12] == (225, 21)
assert [i+1 for i, (v, _) in enumerate(controls) if v == 225] == [13]
for a, b, x, y in [(271,291,2,27), (293,314,37,55), (316,337,62,85),
                   (339,342,92,99), (344,365,100,121)]:
    print(a, b, amounts(span(six, a, b)), x, y, amounts(span(third, x, y)))
for start, end in [(7,27), (34,36), (41,54), (100,122)]:
    r = span(third, start, end)
    print("Literal range", start, end, notes[r[0]], sum(amounts(r)))
for i in (28, 56, 57, 86):
    print(i, notes[span(third, i, i)[0]])
