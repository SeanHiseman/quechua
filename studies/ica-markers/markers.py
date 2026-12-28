"""Check candidate markers on UR093 and UR058A/B using OKR and the 689 master CSV."""
import csv
import re
import sqlite3
from collections import Counter, defaultdict, namedtuple
from fractions import Fraction
from itertools import combinations, pairwise
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parents[1] / "data/khipu.db"
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
if not DB.exists() and not MASTER.exists():
    data = HERE.parents[2] / "datasets"
    DB = next((data / "open-khipu-repository-2.1.0").rglob(DB.name))
    MASTER = next((data / "what-the-khipus-add-up-to-689").rglob(MASTER.name))

focus = "KH0329"
cue = re.compile(r"W/[A-Z0-9]+-[A-Z0-9]+").fullmatch
reverse = re.compile(r"[A-Z0-9]+(?:-[A-Z0-9]+)+/W").fullmatch
Cord = namedtuple("Cord", "id num group slot value colour")
pendants, children = defaultdict(list), defaultdict(list)
db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
ranges = defaultdict(list)
for key, colour in db.execute("""
    SELECT cord_id, full_color FROM ascher_cord_color
    WHERE pcord_flag=0 ORDER BY cord_id, range_beg, color_id"""):
    ranges[key].append(colour.replace(" ", ""))
for kh, level, parent, key, num, group, slot, value in db.execute("""
    SELECT m.okr_num, c.cord_level, c.pendant_from, c.cord_id, c.cord_ordinal,
           c.cluster_id, c.cluster_ordinal, v.total
    FROM cord c JOIN khipu_main m USING (khipu_id)
    LEFT JOIN (SELECT cord_id, sum(knot_value_type) AS total FROM knot GROUP BY cord_id) v
      USING (cord_id)
    WHERE c.cord_level>0 ORDER BY c.cord_ordinal, c.cord_id"""):
    cord = Cord(key, num, group, slot, value, "/".join(ranges[key]))
    if level == 1:
        pendants[kh].append(cord)
    else:
        children[parent].append(cord)
types = defaultdict(set)
for key, kind in db.execute("SELECT cord_id, type_code FROM knot"):
    types[key].add(kind)
db.close()


def groups(row):
    by_group = defaultdict(list)
    for p in row:
        if p.group:
            by_group[p.group].append(p)
    return list(by_group.values())


def deep(p):
    return any(children[s.id] for s in children[p.id])


def has_two(row, width=2):
    return any(p.value == 2 for p in row[-width:])


ps = pendants[focus]
gs = groups(ps)
assert [p.num for p in ps] == list(range(1, 224)) and sum(map(len, gs)) == 223
ends = [g[-1].num for g in gs]
roots = [p for p in ps if deep(p)]
marks = [p for p in ps if cue(p.colour)]
branch_ends = [g[-1].num for g in gs if any(map(deep, g))]
print("Recorded group ends", ends)
print("Branch group ends", branch_ends)
print("Window width, groups with a 2 (deep, other)")
for w in (1, 2, 3):
    print(w, [sum(has_two(g, w) for g in gs if any(map(deep, g)) == b) for b in (True, False)])
assert branch_ends == [g[-1].num for g in gs if has_two(g)] == [38, 76, 115, 149, 189, 223]

# Given the number of branches, choose boundaries using group lengths alone.
splits = []
for cuts in combinations(ends[:-1], len(roots) - 1):
    bounds = (0, *cuts, ends[-1])
    lengths = [b - a for a, b in pairwise(bounds)]
    splits.append((max(lengths) - min(lengths), bounds, lengths))
splits.sort()
print("Partitions, best and runner-up", len(splits), *splits[:2])
assert splits[0][0] < splits[1][0] and list(splits[0][1][1:]) == branch_ends

print("Section, >=20, three ranges with 10, cue, root, first child, 2 near end")
for (a, b), m, p in zip(pairwise(splits[0][1]), marks, roots, strict=True):
    row = ps[a:b]
    s = children[p.id][0]
    assert a < m.num < p.num <= b and m.group == p.group and p.num - m.num <= 3
    assert s.num == 1 and len(children[s.id]) == 8
    print((a + 1, b), [(x.num, x.value) for x in row if (x.value or 0) >= 20],
          [x.num for x in row if len(ranges[x.id]) == 3 and x.value == 10],
          m.num, m.colour, m.value, p.num, s.colour, s.value,
          [x.num for x in row[-2:] if x.value == 2])
subs = [(p.num, s) for p in ps for s in children[p.id]]
print("With subsidiaries, subsidiaries, grandchildren", sum(bool(children[p.id]) for p in ps),
      len(subs), sum(len(children[s.id]) for _, s in subs))
print("Twisted colours on subsidiaries", [(i, s.num, s.colour) for i, s in subs if "-" in s.colour])
print("Reverse", [(x.num, x.colour, x.value) for x in ps if reverse(x.colour)])
print("All 2s", sum(x.value == 2 for x in ps))
print("Full matches at circular shifts", [j for j in range(len(ps))
      if all(any(1 <= (p.num - m.num - j) % len(ps) <= 3 for m in marks) for p in roots)])

# Relocate one cue per branch group, conditioning on progressively more colour information.
for prefix in ("", "W/"):
    chance = Fraction(1)
    for p in roots:
        pool = [x for x in ps if x.group == p.group and len(ranges[x.id]) == 2
                and x.colour.startswith(prefix)]
        chance *= Fraction(sum(1 <= p.num - x.num <= 3 for x in pool), len(pool))
    print("Conditional placement fraction", repr(prefix), chance)

# Test transfer. Compare proportions within each object having both types of group.
directions, pooled = Counter(), Counter()
print("Objects with pendants", len(pendants))
for kh, row in sorted(pendants.items()):
    if kh == focus:
        continue
    for m in row:
        if cue(m.colour):
            print("Other cue", kh, m.num, m.colour, [p.num for p in row if deep(p) and 1 <= p.num - m.num <= 3])
    counts = Counter((any(map(deep, g)), has_two(g)) for g in groups(row)
                     if len(g) >= 3 and [p.slot for p in g] == list(range(1, len(g) + 1)))
    n, y = (sum(counts[b, t] for t in (False, True)) for b in (False, True))
    if n and y:
        pooled.update(counts)
        delta = counts[True, True] * n - counts[False, True] * y
        directions[(delta > 0) - (delta < 0)] += 1
print("Higher (+1), lower (-1), equal (0)", directions, "Pooled (deep, two)", pooled)

# Overlapping transcription. Keep the order of ranges, allow different orders of plies.
with MASTER.open(encoding="utf-8-sig") as f:
    records, fragments = [], []
    for r in csv.DictReader(f):
        if r["tipo"] == "p" and r["kh_id"] == focus:
            records.append(r)
        if r["tipo"] == "p" and r["kh_id"] in ("KH0294", "KH0295"):
            fragments.append(r)
rows = [r for r in records if r["nivel"] == "0"]
assert [r["cuerda"] for r in rows] == [f"p{p.num}" for p in ps]
assert [int(r["grupo"]) for r in rows] == [i for i, g in enumerate(gs) for _ in g]
assert [r["cuerda"] for r in rows if cue(re.sub(r"\([^)]*\)", "", r["color"]))] == [f"p{p.num}" for p in marks]
assert {r["padre"] for r in records if r["nivel"] == "2"} == {f"p{p.num}s1" for p in roots}
assert [r["cuerda"] for r in rows if r["valor"] == "2"] == [f"p{p.num}" for p in ps if p.value == 2]
print("CSV agrees on groups, cues, branch parents and positions of 2s.")

# UR058A and B may belong to one object. Compare immediate subsidiaries only.
pair = ("KH0294", "KH0295")
selected = ("AB-W", "KB-W", "LK-W", "PR")


def code(colour):
    return "-".join(sorted(colour.split("-")))


observed = {}
for kh in pair:
    ss = [s for p in pendants[kh] for s in children[p.id]]
    print(kh, "first-level subsidiaries", len(ss))
    for colour in selected:
        cords = [s for s in ss if code(s.colour) == colour]
        print(colour, len(cords), "branching", sum(bool(children[s.id]) for s in cords),
              "knot types", Counter("".join(sorted(types[s.id])) for s in cords),
              "values", Counter(s.value for s in cords))
    matched = []
    for p in pendants[kh]:
        small, tens = [], []
        for s in children[p.id]:
            c = code(s.colour)
            if c in selected:
                observed[kh, f"p{p.num}s{s.num}"] = (c, s.value or 0, bool(children[s.id]))
                if c == "AB-W" or (kh, p.num) in (("KH0294", 7), ("KH0295", 39)):
                    print(f"p{p.num}s{s.num}", c, s.value, "children", len(children[s.id]))
            if c == "PR" and s.value:
                assert 1 <= s.value <= 6 and types[s.id] in ({"E"}, {"L"})
                small.append(s.num)
            if c in ("KB-W", "LK-W") and s.value:
                assert s.value % 10 == 0 and types[s.id] == {"S"}
                tens.append(s.num)
        if small and tens:
            assert len(small) == len(tens) == 1
            matched.append((p.num, small[0], tens[0]))
    print("Pendant, PR position, twisted position", matched)
    print("PR first", sum(a < b for _, a, b in matched), "of", len(matched))

parents = {(r["kh_id"], r["padre"]) for r in fragments if r["nivel"] == "2"}
check = {(r["kh_id"], r["cuerda"]): (code(r["color"]), int(r["valor"] or 0),
         (r["kh_id"], r["cuerda"]) in parents) for r in fragments
         if r["nivel"] == "1" and code(r["color"]) in selected}
assert check == observed and len(check) == 95
print("CSV agrees on all 95 selected subsidiaries (no knot total counted as 0 for this check).")
for kh in ("KH0268", "KH0320", "KH0369", "KH0373"):
    print("Other Playa Miller record", kh,
          [(p.num, s.num, s.colour, s.value, bool(children[s.id])) for p in pendants[kh]
           for s in children[p.id] if code(s.colour) in selected])
