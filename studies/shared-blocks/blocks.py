"""Is there a fixed block of neighbouring places whose cords add up to full tens? Run: python studies/shared-blocks/blocks.py outline|known|power|test"""
import random
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "ur190-sections")]
import turned
from lists import FAMILIES
import sections as ur190

KNOWN = {"UR190", "AS066", "AS156", "UR1161", "HP037"}          # they set the rule, so they stay out
KNOTTED = {"UR039", "UR050", "UR051", "UR052", "UR054", "UR055", "UR110", "UR112", "UR144"}     # cords with rows of long knots, not decimal numbers
NAMED = "UR199"                                                 # the prediction made in advance
ROWS, LONGEST, SUMS, DRAWS = 5, 5, 4, 2000                      # rows of one size; cords in a block; different sums a block needs


def load():
    """{khipu: {row length: [row]}}; a row is one group, a broken cord is None."""
    out = {}
    for k, groups in turned.load()[0].items():
        kinds = defaultdict(list)
        for g in groups:
            if len(g) > 1:
                kinds[len(g)].append([None if c[2] is None else int(c[2]) for c in g])
        kinds = {n: rows for n, rows in kinds.items() if len(rows) >= ROWS}
        if kinds:
            out[k] = kinds
    return out


def counts(rows):
    """{(first place, cords): (sums that are full tens, sums)}; a sum needs whole cords, two of them used and one no full ten; equal rows count once."""
    out = {}
    for i in range(len(rows[0])-1):
        for n in range(2, min(LONGEST, len(rows[0])-i)+1):
            seen = set()
            for r in rows:
                x = tuple(r[i:i+n])
                if None not in x and sum(v > 0 for v in x) > 1 and any(v % 10 for v in x):
                    seen.add(x)
            if len(seen) >= SUMS:
                out[i, n] = sum(sum(x) % 10 == 0 for x in seen), len(seen)
    return out


def score(kinds):
    """Best block of the khipu: how far its full tens lie above one in ten."""
    best = (-9, None)
    for size, rows in kinds.items():
        for block, (h, n) in counts(rows).items():
            best = max(best, ((h-.1*n)/(.09*n)**.5, (size, *block, h, n)))
    return best


def luck(a):
    """p for the best block, against numbers exchanged between rows in the same place."""
    k, kinds, draws = a
    real, block = score(kinds)
    if block is None:
        return k, None, None
    rng, hits = random.Random(5), 0
    fake = {n: [list(r) for r in rows] for n, rows in kinds.items()}
    at = {n: [[i for i, r in enumerate(rows) if r[c] is not None] for c in range(n)] for n, rows in kinds.items()}
    for d in range(1, draws+1):
        for n, rows in fake.items():
            for c in range(n):
                v = [rows[i][c] for i in at[n][c]]
                rng.shuffle(v)
                for i, x in zip(at[n][c], v):
                    rows[i][c] = x
        hits += score(fake)[0] >= real-1e-9
        if hits >= 40:
            return k, hits/d, block
    return k, (1+hits)/(1+draws), block


def corpus():
    data = load()
    data = {k: v for k, v in data.items() if k not in KNOWN | KNOTTED and score(v)[1]}
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    best = {}
    for k in sorted(data, key=lambda k: (-sum(len(r)*n for n, r in data[k].items()), k)):
        best.setdefault(family(k), k)
    return {k: data[k] for k in sorted(best.values())}


def outline():
    data = corpus()
    print(len(data), "khipus,", sum(len(r) for v in data.values() for r in v.values()), "rows;", NAMED, {n: len(r) for n, r in data[NAMED].items()} if NAMED in data else "missing")


def known():
    """UR190 cut into its sections, with places missing at the front or end left out."""
    rows = []
    for s, at in ur190.START.items():
        rows.append([(lambda c: None if c[1] else c[0])(ur190.UR190[at-11+i]) if s <= at-11+i <= ur190.END[s] else None for i in range(1, 37)])
    print("UR190, broken cords left out:", luck(("UR190", {36: rows}, DRAWS)))
    rows = [[ur190.UR190[at-11+i][0] if s <= at-11+i <= ur190.END[s] else None for i in range(1, 37)] for s, at in ur190.START.items()]
    print("UR190, broken cords as read: ", luck(("UR190", {36: rows}, DRAWS)))


def plant(a):
    """In the largest kind of row a random block of two to four places gets a full-ten sum in 80% of the rows."""
    k, kinds, seed = a
    rng = random.Random(f"{k}{seed}")
    size = max(kinds, key=lambda n: (len(kinds[n]), n))
    rows = [list(r) for r in kinds[size]]
    n = min(size, rng.choice((2, 3, 4)))
    i = rng.randrange(size-n+1)
    for r in rows:
        if None not in r[i:i+n] and sum(r[i:i+n]) and rng.random() < .8:
            r[i+n-1] += -sum(r[i:i+n]) % 10
    return luck((k, {**kinds, size: rows}, 400))[1]


def power():
    data = corpus()
    with Pool(6) as pool:
        ps = pool.map(plant, [(k, v, s) for k, v in data.items() for s in range(2)], 2)
        own = pool.map(plant, [(NAMED, data[NAMED], s) for s in range(60)], 2)
    print(f"planted block found at p < 0.05 on {sum(p is not None and p < .05 for p in ps)} of {len(ps)}, at p < 0.005 on {sum(p is not None and p < .005 for p in ps)}; on {NAMED} {sum(p is not None and p < .05 for p in own)} of {len(own)}")


def test():
    data = corpus()
    with Pool(6) as pool:
        r = {k: (p, b) for k, p, b in pool.imap_unordered(luck, [(k, v, DRAWS) for k, v in data.items()], 2)}
    ranked = sorted(r, key=lambda k: r[k][0])
    passed = max((i for i, k in enumerate(ranked, 1) if r[k][0] <= .05*i/len(ranked)), default=0)
    tell = lambda k: f"p {r[k][0]:.4f}, rows of {r[k][1][0]}, places {r[k][1][1]+1}-{r[k][1][1]+r[k][1][2]}: {r[k][1][3]} of {r[k][1][4]} sums are full tens"
    print(f"{NAMED}: {tell(NAMED)}")
    print(f"all: p < 0.05 on {sum(p < .05 for p, _ in r.values())} of {len(r)}, expected {.05*len(r):.1f}; pass BH 5%: {ranked[:passed]}")
    for k in ranked[:10]:
        print(f"  {k:9} {tell(k)}")


# >>> Added after the results
def after():
    """UR199 as four lists of seven rows: sums down the columns. Two rows of three cords lack the second cord."""
    import csv
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        v = {int(r["cuerda"][1:]): (int(float(r["valor"] or 0)), r["terminacion"] == "B", bool(r["nudos"])) for r in csv.DictReader(f) if r["kfg_id"] == NAMED}
    lists = {"first list, rows of 5": [range(p, p+5) for p in range(2, 33, 5)], "first list, rows of 4": [(37, None, 38, 39)]+[range(p, p+4) for p in range(40, 61, 4)],
             "second list, rows of 5": [range(p, p+5) for p in range(64, 95, 5)], "second list, rows of 4": [range(p, p+4) for p in range(99, 120, 4)]+[(123, None, 124, 125)]}
    hits = []
    for name, rows in lists.items():
        print(name)
        for place, col in enumerate(zip(*rows), 1):
            x = [v[p] for p in col if p]
            state = "a broken cord is empty" if any(b and not k for _, b, k in x) else "broken cords as read" if any(b for _, b, _ in x) else "all whole"
            total = sum(a for a, *_ in x)
            if state != "a broken cord is empty":
                hits.append((total % 10 == 0, state))
            print(f"  place {place}: {' '.join(f'{a}{chr(126) if b else str()}' for a, b, _ in x)} = {total} ({state})")
    from math import comb
    n, h = len(hits), sum(a for a, _ in hits)
    print(f"columns with a number on every cord: {h} of {n} add up to a full ten, chance of as many {sum(comb(n, i)*.1**i*.9**(n-i) for i in range(h, n+1)):.1e}; all whole {[a for a, q in hits if q == 'all whole']}")
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "known": known, "power": power, "test": test, "after": after}[stage]()
