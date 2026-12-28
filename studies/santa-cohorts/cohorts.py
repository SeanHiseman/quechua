"""Test the order and possible sources of quantities on four Santa khipus."""
import csv
from collections import Counter, defaultdict, namedtuple
from itertools import groupby, pairwise, permutations
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
if not MASTER.exists():
    MASTER = next((HERE.parents[2] / "datasets/what-the-khipus-add-up-to-689").rglob(MASTER.name))

skip = {"UR088": set(), "UR089": {73, 140}, "UR090": {31, 38, 57, 58, 59, 60}, "UR091": set()}
cords, subs, attached = defaultdict(dict), Counter(), defaultdict(list)
with MASTER.open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        k = r["kfg_id"]
        if k not in skip or r["tipo"] != "p":
            continue
        if r["nivel"] == "0":
            cords[k][int(r["cuerda"][1:])] = r
        elif r["nivel"] == "1":
            subs[k, int(r["padre"][1:])] += int(r["valor"])
            if k == "UR089":
                attached[int(r["padre"][1:])].append(r)

Row = namedtuple("Row", "p c1 c2 c3 c4 c5 c6 s2 s4 s5 damaged")

# All differences from the master on UR089, Bonilla v1.1, p231_consenso.csv, radicati.
rad_p = {8: 23, 32: 17, 57: 6, 128: 6, 132: 10}
rad_s = {3: 16, 10: 2, 21: 16, 26: 0, 28: 3, 46: 5, 75: 11, 119: 2, 123: 1, 156: 5}


def rows(k, mode):
    omit = skip[k]
    if k == "UR090" and mode == "other cut":
        omit = {31, 38, 63, 64, 65, 66}
    ids = sorted(cords[k].keys() - omit)
    assert len(ids) % 6 == 0
    if k == "UR091" and mode == "proposal":
        ids[39], ids[40] = 41, 40
    for i in range(0, len(ids), 6):
        ns = ids[i:i+6]
        values = [int(cords[k][n]["valor"]) for n in ns]
        sums = [subs[k, n] for n in ns]
        if mode == "Radicati":
            values = [rad_p.get(n, v) for n, v in zip(ns, values)]
            sums = [rad_s.get(n, v) for n, v in zip(ns, sums)]
        if k == "UR090" and mode == "proposal" and ns[3] in (82, 88, 94):
            values[3] += 90
        if k == "UR089" and mode == "p186=10" and ns[3] == 186:
            values[3] = 10
        damaged = {j for j, n in enumerate(ns, 1) if cords[k][n]["terminacion"] == "B"
                   or "broken" in cords[k][n]["notas"].lower()}
        yield Row(ns[0], *values, sums[1], sums[3], sums[4], damaged)


def needed(x, y):
    return y.c2 + y.s2 - x.c2, y.c4 + y.s4 - x.c4


def checks(x, y):
    a, b = needed(x, y)
    return x.c3 == a, x.c5 == b, x.c6 == y.c5 + y.s5


def rotate(rs, distribution):
    """Convolve the exact score distributions over equal-c1 runs."""
    observed = steps = 0
    for key, run in groupby(rs, lambda x: x.c1):
        pairs = list(pairwise(run))
        if key <= 0 or not pairs:
            continue
        steps += len(pairs)
        changes = [needed(x, y) for x, y in pairs]
        inputs = [(x.c3, x.c5) for x, y in pairs]
        scores = [sum(a == b and a > 0 for u, v in zip(inputs[d:] + inputs[:d], changes)
                      for a, b in zip(u, v)) for d in range(len(inputs))]
        observed += scores[0]
        new = Counter()
        for score, count in distribution.items():
            for s in scores:
                new[score + s] += count
        distribution = new
    return steps, observed, distribution


def compare(mode):
    print("\n", mode)
    distribution = Counter({0: 1})
    total = Counter()
    pool = []
    for k in (["UR089"] if mode == "Radicati" else skip):
        rs = list(rows(k, mode))
        active = [r for r in rs if any(r[1:7])]
        pool.extend((k, r) for r in active)
        pairs = [(x, y) for x, y in pairwise(rs) if any(x[1:7]) and any(y[1:7])]
        runs = len(active) - len(pairs)
        demand = sorted(r.c3 + r.c5 for r in active)
        supply = sorted(r.c6 for r in active)
        counts = Counter(steps=len(pairs), runs=runs, min_demand=sum(demand[:-runs]),
                         max_supply=sum(supply[runs:]), ordered=len(active)*(len(active)-1))
        for x, y in pairs:
            counts["both_fail"] += y.c3 + y.c5 > x.c6
            counts["five_fits"] += y.c5 <= x.c6
            counts["equal"] += y.c5 == x.c6
            counts["net_equal"] += y.c5 + y.s5 == x.c6
            if min(x.c6, y.c3, y.c5) > 0 and 6 not in x.damaged and not y.damaged & {3, 5}:
                counts["screened"] += 1
                counts["screened_fail"] += y.c3 + y.c5 > x.c6
        for r in active:
            if min(r.c3, r.c6) > 0 and not r.damaged & {3, 6}:
                counts["same_row"] += 1
                counts["three"] += r.c3
                counts["six"] += r.c6
                counts["smaller"] += r.c3 < r.c6
                counts["larger"] += r.c3 > r.c6
        for x, y in permutations(active, 2):
            first, second, carry = checks(x, y)
            if second and carry:
                counts["second_carry"] += 1
                counts["neighbours"] += (x, y) in pairs
                counts["all_three"] += first
                counts["all_neighbours"] += first and (x, y) in pairs
                if mode in ("CSV", "Radicati"):
                    print(k, x.p, "->", y.p, "adjacent", (x, y) in pairs, "first", first)
        counts["within"], counts["score"], distribution = rotate(rs, distribution)
        total.update(counts)
        print(k, dict(counts))
    print("Total", dict(total))
    cross = [(k, x.p, j, y.p) for (k, x), (j, y) in permutations(pool, 2)
             if k != j and all(checks(x, y)[1:])]
    print("Other-object pairs", len(pool)*(len(pool)-1) - total["ordered"], "matches", cross)
    n = sum(distribution.values())
    print("Mean", sum(s*f for s, f in distribution.items()) / n,
          "at least observed", sum(f for s, f in distribution.items() if s >= total["score"]), "/", n)


for mode in ("CSV", "proposal", "other cut", "p186=10", "Radicati"):
    compare(mode)

passage = [r for r in rows("UR089", "CSV") if 153 <= r.p <= 183]
for r in passage:
    print(r)
assert len(passage) == 6 and all(all(checks(x, y)) for x, y in pairwise(passage))
for field in ("c3", "c5", "c6", "s2", "s4", "s5"):
    print(field, sum(getattr(r, field) for r in (passage[1:] if field.startswith("s") else passage[:-1])))
print("p186", cords["UR089"][186]["nudos"])

# Hide one term in each balance. Never use an inferred value to predict another.
tests = defaultdict(list)
for x, y in pairwise(rows("UR089", "CSV")):
    if not any(x[1:7]) or not any(y[1:7]):
        continue
    a, b = needed(x, y)
    for role, terms, error in [
        ("c3", [cords["UR089"][x.p+2]], a - x.c3),
        ("s2", attached[y.p+1], x.c3 - a),
        ("s4", attached[y.p+3], x.c5 - b),
    ]:
        for term in terms:
            v = int(term["valor"])
            if term["terminacion"] == "B" and v == 0:
                print("Broken", term["cuerda"], term["largo"], "prediction", v + error)
            if v > 0 and term["terminacion"] != "B" and "broken" not in term["notas"].lower():
                tests[role].append((x.p, error == 0))
for role, cases in tests.items():
    outside = [ok for p, ok in cases if not 153 <= p <= 177]
    print("Masked", role, sum(ok for p, ok in cases), "/", len(cases),
          "outside five steps", sum(outside), "/", len(outside))
