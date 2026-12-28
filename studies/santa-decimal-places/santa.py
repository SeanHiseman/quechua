"""Read decimal places on UR090. Run beside maestro_cuerdas.csv and khipu.db."""
import csv
import re
import sqlite3
from collections import Counter, defaultdict
from itertools import pairwise, permutations, product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
DB = HERE.parents[1] / "data/khipu.db"
if not MASTER.exists() and not DB.exists():
    data = HERE.parents[2] / "datasets"
    MASTER = next((data / "what-the-khipus-add-up-to-689").rglob(MASTER.name))
    DB = next((data / "open-khipu-repository-2.1.0").rglob(DB.name))

target = "KH0326"
values, clusters = defaultdict(dict), defaultdict(dict)
subs = Counter()
with MASTER.open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        k = r["kh_id"]
        if r["tipo"] != "p":
            continue
        if k == target and r["nivel"] == "1":
            subs[int(r["padre"][1:])] += int(r["valor"])
        if r["nivel"] == "0" and re.fullmatch(r"p\d+", r["cuerda"]):
            n = int(r["cuerda"][1:])
            values[k][n] = int(float(r["valor"] or 0))
            clusters[k][n] = [(int(c), float(d)) for c, d in
                              re.findall(r"(\d+)S\(([\d.]+),", r["nudos"])]


def windows(k):
    """Distances to single-knot clusters relative to the two neighbouring tens."""
    for n, x in clusters[k].items():
        if not x or x[0][0] != 1 or len(x) > 2:
            continue
        right = [clusters[k].get(i, []) for i in (n + 1, n + 2)]
        if not all(len(z) == 1 and 1 <= z[0][0] <= 9 and z[0][1] > 0 for z in right):
            continue
        if k != target and any(values[k][i] // 10 != z[0][0]
                               for i, z in enumerate(right, n + 1)):
            continue
        scale = mean(z[0][1] for z in right)
        yield n, scale, [d / scale for c, d in x]


# Calibrate on UR088 only. Its two visible bands bracket a gap.
anchors = [r for n, _, r in windows("KH0324") if len(r) == 2]
high, low = zip(*anchors)
cut = (max(high) + min(low)) / 2
print("Anchors, hundreds range, tens range, cutoff", len(anchors),
      (min(high), max(high)), (min(low), max(low)), cut)

# Outside Santa, evaluate both bands separately, then cords with just one band.
for bands in (2, 1):
    counts, objects = Counter(), set()
    for k in values:
        if "KH0323" <= k <= "KH0328":
            continue
        for n, _, ratios in windows(k):
            v = values[k][n]
            if len(ratios) != bands:
                continue
            if bands == 2 and v // 10 == 10 + clusters[k][n][1][0]:
                labels = [100, 10]
            elif bands == 1 and v // 10 in (1, 10):
                labels = [100 if v >= 100 else 10]
            else:
                continue
            objects.add(k)
            for label, ratio in zip(labels, ratios):
                counts[label, 100 if ratio < cut else 10] += 1
    print("Bands, objects, (catalogue place, predicted place)", bands, len(objects), counts)

# Check the original OKR cluster positions separately from its assigned values.
db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
okr = Counter()
positions = defaultdict(list)
for n, kind, d, count, total in db.execute("""
    SELECT c.cord_ordinal, k.type_code, z.start_pos, count(*), sum(k.knot_value_type)
    FROM khipu_main m JOIN cord c USING (khipu_id) JOIN knot k USING (cord_id)
    JOIN knot_cluster z ON z.cluster_id=k.cluster_id
    WHERE m.okr_num=? AND c.cord_level=1
    GROUP BY c.cord_ordinal, z.cluster_id, k.type_code ORDER BY z.start_pos""", (target,)):
    okr[n] += total
    if kind == "S":
        positions[n].append((count, d))
db.close()
base = values[target]
assert len(base) == 108
assert all(positions[n] == clusters[target][n] for n in base)
print("Single-knot distances match OKR. Pendants with different totals:",
      sum(okr[n] != v for n, v in base.items()))
changes = {}
for n, scale, ratios in windows(target):
    print("p", n, "clusters", clusters[target][n], "reference", scale,
          "ratios", [round(x, 3) for x in ratios], "CSV", base[n], "OKR", okr[n])
    if len(ratios) == 1:
        candidate = (100 if ratios[0] < cut else 10) + base[n] % 10
        if candidate != base[n]:
            changes[n] = candidate
            print("Separate reference ratios",
                  [round(clusters[target][n][0][1] / clusters[target][i][0][1], 3)
                   for i in (n+1, n+2)])
print("Proposed changes", changes)
assert changes == {54: 109, 82: 100, 88: 103, 94: 105}

# Bonilla P102 colour grouping. Keep the entire eight-row tail, including failures.
starts = list(range(61, 104, 6))
proposal = base | changes
for n in starts:
    print("p", n, "row", [proposal[i] for i in range(n, n + 6)],
          "subs", [subs[i] for i in range(n, n + 6)])


def errors(v, n, m):
    # Left minus right for the two balances and the transfer to the next row.
    return (v[n+1] + v[n+2] - v[m+1] - subs[m+1],
            v[n+3] + v[n+4] - v[m+3] - subs[m+3],
            v[n+5] - v[m+4])


for n, m in pairwise(starts):
    print(n, "to", m, "CSV", errors(base, n, m), "proposal", errors(proposal, n, m))
for name, v in (("CSV", base), ("proposal", proposal)):
    edges = [(n, m) for n, m in permutations(starts, 2) if not any(errors(v, n, m))]
    print(name, "fully balanced ordered pairs", edges)
assert edges == [(67, 73), (73, 79)]
scores = []
for choices in product((base, proposal), repeat=3):
    v = base | {n: choice[n] for n, choice in zip((82, 88, 94), choices)}
    residuals = [errors(v, n, m)[1] for n, m in pairwise(starts)]
    scores.append((sum(map(abs, residuals)), [v[n] for n in (82, 88, 94)], residuals))
print("Absolute discrepancy, readings, all seven signed discrepancies")
for score in sorted(scores):
    print(*score)
assert min(scores)[:2] == (24, [100, 103, 105])
