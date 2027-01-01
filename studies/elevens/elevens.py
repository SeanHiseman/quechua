"""Is one added for every ten? Run: python studies/elevens/elevens.py outline|known|power|test"""
import csv
import random
import sys
from collections import Counter, defaultdict
from math import comb
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "ur190-sections", "shared-blocks")]
import turned
from blocks import KNOTTED
from lists import FAMILIES

KNOWN = {"UR199", "HP055", "UR1084", "UR1141", "HP037"}         # they set the question; HP037 has thirds of 400
DRAWS = 2000


def load():
    """{khipu: (groups of main cords as numbers or None when broken, [(main, side)])}, one khipu per family."""
    raw, sides, main = turned.load()[0], defaultdict(list), {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k = r["kfg_id"] or r["kh_id"]
            main[k, r["cuerda"]] = None if r["terminacion"] == "B" or not r["valor"] else int(float(r["valor"]))
            if r["nivel"] == "1":
                sides[k].append((r["padre"], r["cuerda"]))
    family, best = lambda k: min(next((f for f in FAMILIES if k in f), {k})), {}
    for k in sorted(raw, key=lambda k: (-sum(map(len, raw[k])), k)):
        if k not in KNOTTED:
            best.setdefault(family(k), k)
    out = {}
    for k in sorted(best.values()):
        out[k] = [[main[k, c[0]] for c in g] for g in raw[k]], [(main.get((k, a)), main[k, b]) for a, b in sides[k]]
    return out


def corpus():
    return {k: v for k, v in load().items() if k not in KNOWN}


def twins(numbers, rng=None):
    """Of the different numbers 21 to 99 that are no full tens: how many have equal digits; with rng the units are dealt out anew."""
    v = sorted({x for x in numbers if x and 20 < x < 100 and x % 10})
    units = [x % 10 for x in v]
    if rng:
        rng.shuffle(units)
    return sum(x//10 == u for x, u in zip(v, units)), len(v)


def tenths(pairs, rng=None):
    """Pairs where one number is a full ten and the other exactly a tenth of it."""
    a, b = [x for x, _ in pairs], [y for _, y in pairs]
    if rng:
        b = rng.sample(b, len(b))
    return sum(x == 10*y or y == 10*x for x, y in zip(a, b)), len(pairs)


def parts(k, data):
    groups, sides = data
    numbers = [x for g in groups for x in g]+[y for _, y in sides]
    near = [(x, y) for g in groups for x, y in zip(g, g[1:]) if x and y]
    return numbers, near, [(x, y) for x, y in sides if x and y]


def one(a):
    """Real and shuffled counts on one khipu for the three shuffle tests."""
    k, data, draws, seed = a
    rng, (numbers, near, sides) = random.Random(f"{k}{seed}"), parts(k, data)
    tests = ((twins, numbers), (tenths, near), (tenths, sides))
    return k, [f(x) for f, x in tests], [[f(x, rng)[0] for f, x in tests] for _ in range(draws)]


def together(results):
    out = []
    for i in range(3):
        real, n = sum(r[i][0] for _, r, _ in results), sum(r[i][1] for _, r, _ in results)
        fake = [sum(x) for x in zip(*[[d[i] for d in f] for *_, f in results])]
        out.append((real, n, sum(fake)/len(fake), (1+sum(x >= real for x in fake))/(1+len(fake))))
    return out


def large(data):
    """Different numbers of 100 or more: how many are multiples of 11, against one in eleven."""
    v = [x for k, d in data.items() for x in {x for x in parts(k, d)[0] if x and x >= 100}]
    h, n = sum(x % 11 == 0 for x in v), len(v)
    mean, sd = n/11, (n*10/121)**.5
    from statistics import NormalDist
    return h, n, mean, 1-NormalDist().cdf((h-.5-mean)/sd)


def steps(data):
    """Places in rows of one size where numbers 11 to 99 go up in steps of 11: four or more, at least three in four, two different."""
    found, looked = [], 0
    for k, (groups, _) in data.items():
        kinds = defaultdict(list)
        for g in groups:
            kinds[len(g)].append(g)
        for n, rows in kinds.items():
            for i, col in enumerate(zip(*rows)):
                v = [x for x in col if x and 10 < x < 100]
                if len(v) >= 4 and len(set(v)) > 1:
                    looked += 1
                    m = [x for x in v if x % 11 == 0]
                    if len(m) >= .75*len(v) and len(set(m)) > 1:
                        found.append((k, n, i+1, v))
    return found, looked


def outline():
    data = corpus()
    r = [parts(k, d) for k, d in data.items()]
    print(len(data), "khipus;", sum(twins(n)[1] for n, *_ in r), "different numbers 21-99;", large(data)[1], "different numbers from 100;", sum(len(x) for _, x, _ in r), "neighbours;", sum(len(x) for *_, x in r), "main and side cords;", steps(data)[1], "places for steps")


def known():
    data = {k: v for k, v in load().items() if k in KNOWN}
    for k, d in data.items():
        numbers, near, sides = parts(k, d)
        print(f"{k}: equal digits {twins(numbers)}, tenth next to it {tenths(near)}, tenth on a side cord {tenths(sides)}")
    print("steps of 11:", steps(data)[0])


def plant(a):
    """On a share of the khipus one number in eight becomes 11, 22 ... 99, and one pair in eight a number with its tenth."""
    data, share, seed = a
    rng, out = random.Random(seed), []
    for k, (groups, sides) in data.items():
        if rng.random() < share:
            groups = [[11*rng.randint(1, 5) if x and rng.random() < .125 else x for x in g] for g in groups]
            for g in groups:
                for i in range(len(g)-1):
                    if g[i] and g[i+1] and rng.random() < .125:
                        q = rng.randint(1, 5)
                        g[i:i+2] = [10*q, q]
            sides = [(10*(y % 5+1), y % 5+1) if x and y and rng.random() < .125 else (x, y) for x, y in sides]
        out.append(one((k, (groups, sides), 60, seed)))
    return share, [r[3] < .05 for r in together(out)]


def power():
    data, got = corpus(), defaultdict(list)
    with Pool(6) as pool:
        for s, x in pool.imap_unordered(plant, [(data, s, i) for s in (0, .05, .1, .2) for i in range(24)]):
            got[s].append(x)
    for s, x in sorted(got.items()):
        print(f"{s:.0%} of khipus: equal digits found in {sum(q[0] for q in x)}, tenth next to it in {sum(q[1] for q in x)}, tenth on a side cord in {sum(q[2] for q in x)} of {len(x)} tries")


def test():
    data = corpus()
    with Pool(6) as pool:
        r = pool.map(one, [(k, v, DRAWS, 1) for k, v in data.items()], 4)
    for name, (h, n, m, p) in zip(("equal digits, 22 to 99", "a tenth on the next cord", "a tenth on a side cord"), together(r)):
        print(f"{name}: {h} of {n}, by luck {m:.1f}, p {p:.4f}")
    h, n, m, p = large(data)
    print(f"multiples of 11 from 100: {h} of {n}, by luck {m:.1f}, p {p:.4f}")
    v = Counter(x for k, d in data.items() for x in {x for x in parts(k, d)[0] if x and 10 < x < 100})
    print("khipus with each number:", {11*q: (v[11*q-1], v[11*q], v[11*q+1]) for q in range(1, 10)}, "(one below, the number, one above)")
    for i, name in enumerate(("equal digits", "tenth next", "tenth on side cord")):
        alone = {k: ((1+sum(d[i] >= x[i][0] for d in f))/(1+len(f)), x[i]) for k, x, f in r if x[i][0] > 1}
        ranked = sorted(alone, key=lambda k: alone[k][0])
        passed = max((j for j, k in enumerate(ranked, 1) if alone[k][0] <= .05*j/len(data)), default=0)
        print(f"  {name}: pass BH 5% {ranked[:passed]}; strongest", ", ".join(f"{k} {alone[k][1][0]}/{alone[k][1][1]} p {alone[k][0]:.4f}" for k in ranked[:6]))
    found, looked = steps(data)
    print(f"steps of 11: {len(found)} of {looked} places:", found)


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "known": known, "power": power, "test": test}[stage]()
