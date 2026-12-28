"""Test a 20-place alignment of Leymebamba rows, using OKR 2.1.0."""
import csv
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, groupby
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)
main, groups, children = defaultdict(list), defaultdict(list), defaultdict(list)
num, kind, notes = {}, {}, {}
for k, i, n, level, parent, group, label, note in con.execute("""
    SELECT okr_num,cord_id,cord_ordinal,cord_level,pendant_from,cluster_id,
           cord_classification,cord_notes FROM cord JOIN khipu_main USING(khipu_id)
    ORDER BY khipu_id,cord_ordinal,cord_id"""):
    num[i], kind[i], notes[i] = n, label, note
    if level == 1:
        main[k].append(i)
        groups[k, group].append(i)
    elif level > 1:
        children[parent].append(i)
colour = dict(con.execute("""SELECT cord_id,full_color FROM ascher_cord_color
    WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
values = Counter(dict(con.execute("SELECT cord_id,sum(knot_value_type) FROM knot GROUP BY cord_id")))
six, nine, other = "KH0242", "KH0245", "KH0257"


def tree(i):
    return str(values[i]) + ("(" + ",".join(map(tree, children[i])) + ")" if children[i] else "")


def blank(i):
    return i not in values and not children[i]


def core(row):
    return [i for i in row if colour.get(i) != "VR" and not (colour.get(i) == "GG" and blank(i))]


def move(row):
    return row[:12] + row[16:17] + row[12:16] + row[17:]


def score(x, y):
    return sum(a == b for a, b in zip(x, y, strict=True))


def total(row):
    return sum(values[i] + total(children[i]) for i in row)


# Each loop follows a regular group, ignoring intervening main-cord markers.
seq = [r for (k, g), r in groups.items() if k == six and kind[r[0]] != "M"]
pairs = [(r, children[t[0]]) for r, t in zip(seq, seq[1:]) if kind[t[0]] in ("PA", "TPA")]
rows = [r for r, loop in pairs]
loops = [loop for r, loop in pairs]
lengths = [len(r) + len(loop) for r, loop in pairs]
print("Pairs", lengths, sum(lengths[:12]), sum(lengths[12:]))
assert len(rows) == 24 and all(len(core(r)) == 20 for r in rows)
codes = {colour[i] for r in rows for i in r}
options = [(c, only_blank) for c in sorted(codes) for only_blank in (True, False)]


def keep(i, rules):
    return not any(colour[i] == c and (not only or blank(i)) for c, only in rules)


fits = [rule for rule in combinations(options, 2) if
        all(sum(keep(i, rule) for i in r) == 20 for r in rows)]
print("Colour filters", len(options), fits)
assert fits == [(("GG", True), ("VR", False))]
for k in (six, nine):
    for r in (rows if k == six else [v[::-1] for (x, g), v in groups.items() if x == k and len(v) >= 20]):
        print(k, num[r[0]], "extras after core position", [
            (len(core(r[:p])), num[i], colour[i], tree(i)) for p, i in enumerate(r) if i not in core(r)])

# All two-way searches below leave knot readings unchanged.
keys = {i: tree(i) for r in main.values() for i in r}
source = [list(map(keys.get, core(r))) for r in rows]
predicted = list(map(move, source))
hits = []
prefix = []
windows = 0
for k, r in main.items():
    if k == six:
        continue
    for _, block in groupby(enumerate(r), lambda x: num[x[1]] - x[0]):
        ids = core([i for _, i in block])
        for start in range(len(ids) - 19):
            part = ids[start:start+20]
            for w in (part, part[::-1]):
                windows += 1
                target = list(map(keys.get, w))
                for n, pattern in enumerate(predicted, 1):
                    s = score(pattern, target)
                    if s >= 15:
                        hits.append((s, n, k, num[w[0]], num[w[-1]]))
                    first = s - score(pattern[-3:], target[-3:])
                    if first >= 14:
                        prefix.append((first, n, k, num[w[0]], num[w[-1]]))
print("Objects, directed windows, high scores", len(main), windows, Counter(h[0] for h in hits))
print("Top hits", sorted(hits, reverse=True)[:5])
print("First 17 fields", Counter(h[0] for h in prefix), sorted(prefix, reverse=True)[:8])
assert sorted(h for h in hits if h[0] > 15) == [
    (18, 13, nine, 149, 128), (19, 14, nine, 115, 95),
    (20, 15, nine, 84, 65), (20, 16, nine, 53, 32)]

# Read the four long groups on UR009 from the high-numbered end.
targets = [core(r[::-1])[:20] for (k, g), r in groups.items() if k == nine and len(r) >= 20][::-1]
observed = [list(map(keys.get, r)) for r in targets]
orders = set()
for a in range(20):
    for b in range(20):
        order = list(range(20))
        order.insert(b, order.pop(a))
        orders.add(tuple(order))
points = {o: [score([x[i] for i in o], y) for x, y in zip(source[12:16], observed)]
          for o in orders}
identity = tuple(range(20))
print("Unmoved, moved", points[identity], points[move(identity)])
for omit in (None, 0, 1, 2, 3):
    ranks = sorted((sum(v for i, v in enumerate(s) if i != omit), o) for o, s in points.items())
    print("Orders, omitted row, top two scores", len(ranks), None if omit is None else omit+13,
          ranks[-1][0], ranks[-2][0])
    assert ranks[-1][1] == move(identity) and ranks[-1][0] > ranks[-2][0]

with (here / "leymebamba.csv").open("w", newline="", encoding="utf-8") as out:
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow("row,field6,field9,p6,id6,colour6,tree6,p9,id9,colour9,tree9,match".split(","))
    for n, target in enumerate(targets, 13):
        original = core(rows[n-1])
        print("Row, sums", n, total(original), total(target))
        for pos, (a, b) in enumerate(zip(move(original), target, strict=True), 1):
            writer.writerow([n, original.index(a)+1, pos, num[a], a, colour[a], tree(a),
                             num[b], b, colour[b], tree(b), tree(a) == tree(b)])

# Check the two doubtful knots against alternative rows without scoring the disputed cell.
def mask(reference, choices, pos):
    def visible(r):
        return r[:pos-1] + r[pos:]
    ranks = sorted((score(visible(reference), visible(r)), n, r[pos-1])
                   for n, r in enumerate(choices, 1) if len(r) == len(reference))
    print("Visible matches, row, prediction", ranks[-1], "runner-up", ranks[-2][0])


mask(observed[0], predicted, 2)
p21 = {num[i]: i for i in main[other]}
for width in (6, 9):
    mask([tree(p21[i]) for i in range(122, 122+width)],
         [list(map(tree, r[:width])) for r in loops], 4)
for i in (targets[0][1], p21[125]):
    print(i, notes[i], list(con.execute("""SELECT type_code,knot_value_type,start_pos
        FROM knot JOIN knot_cluster USING(cord_id,cluster_id) WHERE cord_id=? ORDER BY start_pos""", (i,))))

# Compare the two tied sets on UR009 with the loops on UR006.
p9 = {num[i]: i for i in main[nine]}
for n, high, low in ((13, 127, 119), (14, 93, 86), (15, 64, 59)):
    print("Loop and pendants", n, list(map(tree, loops[n-1])),
          [tree(p9[i]) for i in range(high, low-1, -1)], notes[p9[low]])

third = [tree(p21[i]) for i in range(8, 28)]
print("UR021 p8-27", third, score(predicted[12], third), score(observed[0], third))

# The Arica comparison which motivated this test. No revised amounts enter the counts.
def knotted(i):
    return (i in values) + sum(map(knotted, children[i]))


a, b = "KH0294", "KH0295"
p45, p46, p47, p48 = main[b][-4:]
print("Arica p45-48", [(num[i], values[i], knotted(i), len(children[i]), notes[i])
                       for i in (p45, p46, p47, p48)])
print("Blank bundle", all(map(blank, children[p47])))
print("Pendants, twelve knotted, thirty children", sum(map(len, main.values())),
      sum(knotted(i) == 12 for r in main.values() for i in r),
      [i for r in main.values() for i in r if len(children[i]) == 30])
print("Groups and cords", list(con.execute("""SELECT okr_num,count(DISTINCT
    CASE WHEN cord_level=1 THEN cluster_id END),count(*) FROM cord JOIN khipu_main
    USING(khipu_id) WHERE okr_num IN (?,?) GROUP BY okr_num""", (a, b))))
print("B positions", list(con.execute("""SELECT beg_cord,start_position,end_position,
    spacing FROM cord_cluster JOIN khipu_main USING(khipu_id) WHERE okr_num=?
    AND cluster_level=1 ORDER BY ordinal""", (b,))))
print("Lower sum as catalogued", total(children[p45][3:]))
