"""Test field assignments on UR118 and UR119 using the unaltered master and OKR."""
import csv
import re
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, groupby, pairwise, permutations, product
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
main = {"UR118": {}, "UR119": {}}
children = defaultdict(list)
with (DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        k = r["kfg_id"]
        if r["tipo"] != "p":
            continue
        if r["nivel"] == "1":
            children[k, r["padre"]].append(r)
        elif k in main and r["nivel"] == "0":
            main[k][int(r["cuerda"][1:])] = r


def marked(key):
    return any(r["color"] in {"W:AB", "W:MB"} for r in children[key])


paired = {key for key in children if marked(key) and any(r["color"] == "W:KB" for r in children[key])}
print("Paired colours by object", Counter(k for k, parent in sorted(paired)))
rows = {}
wide = []
heights = []
for k, cords in main.items():
    groups = [tuple(g) for _, g in groupby(sorted(cords), lambda p: cords[p]["grupo"])]
    rows[k] = [g for g in groups if len(g) == 6]
    starts = {g[0] for g in rows[k]}
    wide.extend((k, g[0]) for g in groups if len(g) == 8 and g[0]+9 in starts)
    print(k, "group sizes", Counter(map(len, groups)))
    for width in (6, 8):
        hits, pairs = [], []
        for g in groups:
            if len(g) != width:
                continue
            for j, p in enumerate(g, 1):
                key = k, f"p{p}"
                if marked(key):
                    hits.append((p, j))
                if key in paired:
                    pairs.append((p, j))
                if width == 6:
                    for h in re.findall(r"[LE]\(([\d.]+)", cords[p]["nudos"]):
                        heights.append((float(h), k, p))
        print(width, "single cue", Counter(j for p, j in hits), "paired", pairs)
print("Long and figure-eight clusters on sixes", len(heights), sorted(heights)[:2])


def value(k, p):
    return int(main[k][p]["valor"])


def side(k, p):
    return sum(int(r["valor"]) for r in children[k, f"p{p}"])


# Solve for position 2 twice, without using the number recorded there.
eligible = 0
for k, groups in rows.items():
    starts = {g[0] for g in groups}
    for g in groups:
        n = g[0]
        if {n-7, n+7} <= starts and value(k, n-1):
            eligible += 1
            total = value(k, n-1) - sum(value(k, p) for p in g if p != n+1)
            following = value(k, n+8) + side(k, n+8) - value(k, n+2)
            if total == following:
                print("Agreement", k, n+1, total, "recorded", value(k, n+1))
print("Eligible rows", eligible)


def v(p):
    return value("UR118", p)


def gaps(k, a, b):
    sent = (value(k, a[1]) + value(k, a[2]), value(k, a[3]) + value(k, a[4]), value(k, a[5]))
    return tuple(t - value(k, p) - side(k, p) for t, p in zip(sent, (b[1], b[3], b[4])))


def score(errors):
    return sum(map(abs, errors))


def orders(g):
    return [(g[0],) + rest for rest in permutations(g[1:])]


# Rank on incoming amounts alone. Break ties only with the single colour cue.
selected = {}
neighbours = 0
for k, groups in rows.items():
    for prev, group in pairwise(groups):
        n = group[0]
        if n-7 != prev[0]:
            continue
        neighbours += 1
        scores = {g: score(gaps(k, prev, g)) for g in orders(group)}
        best = min(scores.values())
        tied = [g for g in scores if scores[g] == best]
        picks = [g for g in tied if marked((k, f"p{g[2]}"))]
        if len(picks) == 1:
            selected[k, n] = picks[0]
            if picks[0] != group:
                print(k, n, "gain", scores[group]-best, "order", picks[0], gaps(k, prev, picks[0]))
print("Unique assignments", len(selected), "of", neighbours)


def five(g):
    return gaps("UR118", range(60, 66), g) + gaps("UR118", g, range(74, 80))[1:]


group = tuple(range(67, 73))
chosen = selected["UR118", 67]
ranking = sorted((score(five(g)), g) for g in orders(group))
print("Five checks", five(group), five(chosen), ranking[:3])
print("Exact matches", Counter(five(g).count(0) for g in orders(group)))
estimate = v(chosen[1]) + v(chosen[2]) - side("UR118", 75)
print("Prediction for p75", estimate, "catalogue order predicts", v(68)+v(69)-side("UR118", 75))
assert estimate == v(73) - v(74) - sum(map(v, range(76, 80)))
for p in range(74, 80):
    print(p, main["UR118"][p]["nudos"])
run = [chosen if g[0] == 67 else g for g in rows["UR118"] if 53 <= g[0] <= 88]
balances = {g[1]: v(g[1]) for g in run}
balances[75] = estimate
for a, b in pairwise(run):
    start, added = balances[a[1]], v(a[2])
    end, removed = balances[b[1]], side("UR118", b[1])
    print(a[0], "to", b[0], start, "+", added, "=", end, "+", removed)
    assert start + added == end + removed
print("Header gaps as filed", [v(g[0]-1) - sum(map(v, g)) for g in run])


def search(k, left, first, second, right):
    """Reorder two rows and release one amount. No headers, colours or heights."""
    before = {a: gaps(k, left, a) for a in orders(first)}
    after = {b: gaps(k, b, right) for b in orders(second)}
    best = unchanged = float("inf")
    winners = []
    for a, b in product(before, after):
        middle = gaps(k, a, b)
        cost = score(before[a] + middle + after[b])
        unchanged = min(unchanged, cost)
        for g, (x, y, z), (u, w, t) in ((a, before[a], middle), (b, middle, after[b])):
            # Each incident equation asks for one signed change. Any point
            # between two requests minimises their absolute errors. Clamp at zero.
            for p, inc, out in zip(g[1:], (x, None, y, z, None), (u, u, w, w, t)):
                old = value(k, p)
                shifts = (-out,) if inc is None else (-out, inc)
                low = max(-old, min(shifts))
                fit = cost - score(shifts) + sum(abs(s-low) for s in shifts)
                if fit < best:
                    best, winners = fit, []
                if fit == best:
                    winners.append((p, old+low, max(0, old+max(shifts)), g[0], a, b))
    print(k, first[0], "fixed", unchanged, "free", best, "minimisers", len(winners))
    if len(winners) == 1:
        p, low, high, n, a, b = winners[0]
        if low == high:
            total = sum(value(k, i) for i in range(n, n+6) if i != p) + low
            print(f"  p{p}", "estimate", low, "sum", total, "header", value(k, n-1), a, b)
        else:
            print(f"  p{p}", "interval", low, high)


for k, groups in rows.items():
    for window in zip(groups, groups[1:], groups[2:], groups[3:]):
        if all(b[0] - a[0] == 7 for a, b in pairwise(window)):
            search(k, *window)

# Keep positions 1 and 8 fixed. Split the other six between two outgoing balances.
splits = [a for size in range(1, 6) for a in combinations(range(2, 8), size)]


def errors(k, n, a, bonilla=True):
    readings = {41: 300, 114: 306} if bonilla and k == "UR119" else {}

    def amount(p):
        return readings.get(p, value(k, p))

    b = set(range(2, 8)) - set(a)
    return tuple(sum(amount(n+j-1) for j in fields) - amount(p) - side(k, p)
                 for fields, p in ((a, n+10), (b, n+12)))


for k, n in wide:
    print(k, n, "balance gaps", errors(k, n, (2, 3, 4)),
          "transfer", [(value(k, p), side(k, p)) for p in (n+7, n+13)])
for bonilla in (False, True):
    for sample in (wide, wide[:2], wide[2:], *combinations(wide, 3)):
        ranks = sorted((sum(score(errors(k, n, a, bonilla)) for k, n in sample), a) for a in splits)
        print("Bonilla" if bonilla else "Master", [n for k, n in sample], ranks[:3])

# In OKR use pendant ordinals, including top cords, and follow the parent IDs.
db = sqlite3.connect((DATA / "khipu.db").as_uri() + "?mode=ro", uri=True)
colours = defaultdict(set)
for k, p, c in db.execute("""
    SELECT investigator_num, parent.cord_ordinal, full_color
    FROM khipu_main JOIN cord parent USING(khipu_id)
    JOIN cord child ON child.pendant_from = parent.cord_id
    JOIN ascher_cord_color a ON a.cord_id = child.cord_id
    WHERE investigator_num IN ('UR118','UR119') AND child.cord_level = 2
"""):
    colours[k, p].add(c)
for k, cords in main.items():
    for p in cords:
        c = colours[k, p]
        cue = bool(c & {"W:AB", "AB:W", "W:MB", "MB:W"})
        assert cue == marked((k, f"p{p}"))
        assert (cue and bool(c & {"W:KB", "KB:W"})) == ((k, f"p{p}") in paired)
print("OKR p75", db.execute("""
    SELECT c.cord_id, c.investigator_cord_num, cl.start_pos, k.type_code, k.num_turns, k.knot_value_type
    FROM khipu_main JOIN cord c USING(khipu_id) JOIN knot_cluster cl USING(cord_id)
    JOIN knot k ON k.cord_id = c.cord_id AND k.cluster_id = cl.cluster_id
    WHERE investigator_num = 'UR118' AND c.cord_level = 1 AND c.cord_ordinal = 75
    ORDER BY cl.start_pos
""").fetchall())
print("OKR two-turn long knots", db.execute("""
    SELECT knot_value_type, count(*), count(DISTINCT khipu_id)
    FROM knot JOIN cord USING(cord_id)
    WHERE type_code = 'L' AND num_turns = 2 GROUP BY knot_value_type
""").fetchall())
db.close()
