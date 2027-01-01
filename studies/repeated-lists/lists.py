"""Do khipus repeat a list inside themselves, with the first cords fixed? Run: python studies/repeated-lists/lists.py outline|train|power|test ..."""
import csv
import random
import sys
from collections import Counter
from math import comb, log2
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE / "turned-pieces"))
sys.dont_write_bytecode = True
import turned                                                   # loader with the right cord order

FAMILIES = [set(f.split()) for f in (                           # copies and pieces of one khipu, from account_roles.py; UR118 and UR119 are one record
    "UR118 UR119 UR125", "UR087 UR088 UR089 UR090 UR091 UR092", "HP055 UR1084", "UR1175 UR233 UR232",
    "KH0049 UR122 HP036 AS038", "UR053A UR053B UR053C UR053D UR053E", "UR006 UR009 UR021", "UR063 UR064 UR066 UR067 UR068 UR073",
    "UR1114 UR1123", "UR1118 UR218", "MM008 MM015 MM016 UR212 UR1131", "QU002 UR137", "AS159 AS173", "UR255 UR267A",
    "KH0033 UR044", "AS125 UR247", "UR1107 UR237", "AS128 QU013", "UR113 UR271", "MM019 UR131C")]
ACCOUNTS = {"UR087", "UR088", "UR089", "UR090", "UR091", "UR092", "UR118", "UR119"}     # running accounts repeat by their own rule
SEEN = ACCOUNTS | {"UR263", "UR277", "UR005", "UR1116", "AS090_N2"}
LAG, GROUPS = 4, 10
MODES = ("whole", "front", "back")


def load():
    """{khipu: groups of three or more cords as [(number, 2 whole, 1 broken with knots, 0 nothing left)]}"""
    state = {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                whole = r["terminacion"] not in ("B", "R")
                state[r["kfg_id"] or r["kh_id"], r["cuerda"]] = (int(float(r["valor"] or 0)), 2 if whole else 1 if r["nudos"] else 0)
    out = {}
    for k, gs in turned.load()[0].items():
        if k == "UR263":
            gs = [g[::-1] for g in gs[:37][::-1]]+gs[37:]
        gs = [[state[k, c[0]] for c in g] for g in gs if len(g) >= 3]
        gs = [g for g in gs if any(s for _, s in g)]
        if len(gs) >= GROUPS and len({v for g in gs for v, s in g if s == 2}) > 2:
            out[k] = gs
    return out


def table(gs, mode):
    """Score of every pair of groups. Front and back are the first and last half of a group, the middle cord counting in both."""
    n = Counter(v for g in gs for v, s in g if s == 2)
    w = {v: log2(sum(n.values())/c) for v, c in n.items()}
    top = max(w.values())

    def cords(a, b):
        (x, s), (y, t) = a, b
        if not s or not t:
            return 0
        if x == y:
            return w.get(x, top)*(1 if s == t == 2 else .5)
        return -2 if s == t == 2 else 0

    def pair(g, h):
        if mode == "whole":
            return sum(map(cords, g, h))
        half = (min(len(g), len(h))+1)//2
        return sum(map(cords, g[:half], h[:half])) if mode == "front" else sum(map(cords, g[::-1][:half], h[::-1][:half]))
    return [[pair(g, h) for h in gs] for g in gs]


def score(m, order, path=False):
    """Best run of groups that returns, in order, at least LAG groups later. Each pair counts only as far as it beats the neighbouring places."""
    n = len(order)
    last, best, at, keep = [0]*(n+1), 0, None, {}
    for i in range(n-LAG):
        r = m[order[i]]
        row = [0]*(n+1)
        for j in range(i+LAG, n):
            here = r[order[j]]-(r[order[j-1]]+(r[order[j+1]] if j+1 < n else r[order[j-1]]))/2
            v = last[j]+here
            if last[j+1]-2 > v:
                v = last[j+1]-2
            if row[j]-2 > v:
                v = row[j]-2
            if v > 0:
                row[j+1] = v
                if v > best:
                    best, at = v, (i, j)
            if path:
                keep[i, j] = (row[j+1], last[j]+here, last[j+1]-2)
        last = row
    if not path:
        return best
    pairs = []
    while at in keep and keep[at][0] > 0:
        i, j = at
        v, diagonal, up = keep[at]
        if v == diagonal:
            pairs.append((i, j))
        at = (i-1, j-1) if v == diagonal else (i-1, j) if v == up else (i, j-1)
    return best, pairs[::-1]


def chance(gs, mode, draws, seed, stop=40):
    """Share of random group orders that score as high; stops early once it is clearly not rare."""
    m, order, rng = table(gs, mode), list(range(len(gs))), random.Random(seed)
    real, hits = score(m, order), 0
    if real <= 0:
        return 0, 1.0
    for d in range(1, draws+1):
        rng.shuffle(order)
        hits += score(m, order) >= real-1e-9
        if hits >= stop:
            return real, hits/d
    return real, (1+hits)/(1+draws)


def job(a):
    k, gs, mode, draws, seed = a
    return k, mode, chance(gs, mode, draws, seed)


def spread(jobs):
    jobs = sorted(jobs, key=lambda a: -len(a[1]))
    with Pool(6) as pool:
        return {(k, mode): r for k, mode, r in pool.imap_unordered(job, jobs)}


def planted(gs, rng, fixed):
    """Groups in random order, whose second half repeats the first with only the front, or everything, kept."""
    gs = rng.sample(gs, len(gs))
    half = len(gs)//2
    out = gs[:half]
    for g in gs[:half]:
        other = rng.choice([h for h in gs if len(h) == len(g)])
        front = len(g) if fixed == "whole" else (len(g)+1)//2
        out = out+[g[:front]+other[front:]]
    return out


def outline(khipus):
    print(len(khipus), "khipus with", GROUPS, "or more groups of three or more cords;", sum(k not in SEEN for k in khipus), "not seen before; groups on them:",
          sum(len(g) for k, g in khipus.items() if k not in SEEN))


def train(khipus):
    r = spread([("UR263", khipus["UR263"], m, 4000, 1) for m in MODES])
    print("UR263, where the pattern was found:", {m: f"score {r['UR263', m][0]:.1f}, p {r['UR263', m][1]:.4f}" for m in MODES})


def power(khipus):
    rng = random.Random(5)
    ks = [k for k in khipus if k not in SEEN]
    for fixed in ("whole", "front"):
        fake = {k: planted(khipus[k], rng, fixed) for k in ks}
        r = spread([(k, fake[k], m, 400, 2) for k in ks for m in MODES])
        print(f"Second half of the khipu repeats the first, {'everything' if fixed == 'whole' else 'only the front half of each group'} kept:",
              {m: f"p < 0.05 on {sum(r[k, m][1] < .05 for k in ks)}, p < 0.005 on {sum(r[k, m][1] < .005 for k in ks)} of {len(ks)}" for m in MODES})


def test(khipus):
    r = spread([(k, g, m, 4000, 3) for k, g in khipus.items() for m in MODES])
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    ks = sorted((k for k in khipus if k not in SEEN), key=lambda k: r[k, "whole"][1])
    first = {}
    for k in ks:
        first.setdefault(family(k), k)
    ranked = list(first.values())
    passed = max((i for i, k in enumerate(ranked, 1) if r[k, "whole"][1] <= .05*i/len(ranked)), default=0)
    print(f"Q1. {len(ranked)} khipus, one per family. A list returns in order, whole groups: p < 0.05 on {sum(r[k, 'whole'][1] < .05 for k in ranked)}, expected {.05*len(ranked):.1f}; pass BH 5%: {ranked[:passed]}")
    for k in ks[:14]:
        s, pairs = score(table(khipus[k], "whole"), list(range(len(khipus[k]))), True)
        gap = Counter(j-i for i, j in pairs).most_common(1)[0]
        print(f"  {k:8} groups {len(khipus[k]):3} | whole p {r[k, 'whole'][1]:.4f} front {r[k, 'front'][1]:.4f} back {r[k, 'back'][1]:.4f} | {len(pairs)} groups return, mostly {gap[0]} later ({gap[1]})")
    f = [k for k in ranked if r[k, "front"][1] < .05 <= r[k, "back"][1]]
    b = [k for k in ranked if r[k, "back"][1] < .05 <= r[k, "front"][1]]
    both = [k for k in ranked if max(r[k, "back"][1], r[k, "front"][1]) < .05]
    n = len(f)+len(b)
    print(f"Q2. Returns in the front half only: {len(f)} {f}; back half only: {len(b)} {b}; both: {len(both)} {both}")
    print(f"    one-sided p for more fronts {sum(comb(n, i) for i in range(len(f), n+1))/2**n if n else 1:.3f}; expected by luck in each about {.05*len(ranked):.1f}")
    print("Seen before, not counted:", {k: tuple(round(r[k, m][1], 4) for m in MODES) for k in khipus if k in SEEN})


# >>> Added after the results
def kinds():
    """{khipu: [(size, commonest colour) of each group]}, for the same groups as load()."""
    state = load()
    raw, out = turned.load()[0], {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        dead = {(r["kfg_id"] or r["kh_id"], r["cuerda"]) for r in csv.DictReader(f) if r["terminacion"] in ("B", "R") and not r["nudos"]}
    for k in state:
        gs = raw[k]
        if k == "UR263":
            gs = [g[::-1] for g in gs[:37][::-1]]+gs[37:]
        gs = [g for g in gs if len(g) >= 3 and any((k, c[0]) not in dead for c in g)]
        out[k] = [(len(g), Counter(c[1] for c in g).most_common(1)[0][0]) for g in gs]
        assert len(out[k]) == len(state[k])
    return state, out


def within(a):
    """As chance(), but groups change places only with groups of the same kind."""
    k, gs, kind, mode, draws = a
    m, order, rng = table(gs, mode), list(range(len(gs))), random.Random(4)
    real, hits = score(m, order), 0
    places = {}
    for i, x in enumerate(kind):
        places.setdefault(x, []).append(i)
    if real <= 0:
        return k, mode, 1.0
    for d in range(1, draws+1):
        for at in places.values():
            for i, j in zip(at, rng.sample(at, len(at))):
                order[i] = j
        hits += score(m, order) >= real-1e-9
        if hits >= 40:
            return k, mode, hits/d
    return k, mode, (1+hits)/(1+draws)


def after(khipus):
    khipus, kind = kinds()
    size = {k: max(Counter(v).values()) for k, v in kind.items()}
    ks = [k for k in khipus if size[k] >= 8]                    # enough groups of one kind to shuffle
    with Pool(6) as pool:
        r = {(k, mode): p for k, mode, p in pool.imap_unordered(within, [(k, khipus[k], kind[k], m, 4000) for k in ks for m in MODES])}
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    new, first = sorted((k for k in ks if k not in SEEN), key=lambda k: r[k, "whole"]), {}
    for k in new:
        first.setdefault(family(k), k)
    ranked = list(first.values())
    passed = max((i for i, k in enumerate(ranked, 1) if r[k, "whole"] <= .05*i/len(ranked)), default=0)
    print(f"Groups shuffled only within their kind: {len(ranked)} khipus with eight or more groups of one kind; whole p < 0.05 on {sum(r[k, 'whole'] < .05 for k in ranked)}, expected {.05*len(ranked):.1f}; pass BH 5%: {ranked[:passed]}")
    for k in ["UR1057", "UR1176"]+ranked[:6]:
        if (k, "whole") in r:
            print(f"  {k:8} whole {r[k, 'whole']:.4f} front {r[k, 'front']:.4f} back {r[k, 'back']:.4f}")
    f = [k for k in ranked if r[k, "front"] < .05 <= r[k, "back"]]
    b = [k for k in ranked if r[k, "back"] < .05 <= r[k, "front"]]
    print(f"  front only {len(f)} {f}; back only {len(b)} {b}; expected by luck about {.05*len(ranked):.1f} each")
# <<<


if __name__ == "__main__":
    khipus = load()
    for stage in sys.argv[1:] or ["outline", "train", "power", "test"]:
        {"outline": outline, "train": train, "power": power, "test": test, "after": after}[stage](khipus)
