"""Do whole columns of a list add up to full tens? Run: python studies/shared-columns/columns.py outline|power|test"""
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "ur190-sections", "shared-blocks")]
import turned
from blocks import KNOTTED, KNOWN
from lists import FAMILIES

OUT = KNOWN | KNOTTED | {"UR199"}                               # UR199 set this question
ROWS, DRAWS = 4, 2000


def lists(groups):
    """Neighbouring groups of one size, four or more; a group twice as long as its neighbour is two rows."""
    rows = [[None if c[2] is None else int(c[2]) for c in g] for g in groups]
    cut = []
    for i, r in enumerate(rows):
        near = {len(rows[j]) for j in (i-1, i+1) if 0 <= j < len(rows)}
        cut += [r[:len(r)//2], r[len(r)//2:]] if len(r) >= 4 and len(r) % 2 == 0 and len(r)//2 in near and len(r) not in near else [r]
    out, run = [], []
    for r in cut+[[]]:
        if run and len(r) != len(run[0]):
            if len(run) >= ROWS and len(run[0]) > 1:
                out.append(run)
            run = []
        run.append(r)
    return out


def usable(col):
    """No broken cord, two or more used, and at least two that are not full tens themselves."""
    return None not in col and sum(x % 10 > 0 for x in col) > 1


def columns(run):
    return [c for c in zip(*run) if usable(c)]


def load():
    data = {}
    for k, groups in turned.load()[0].items():
        if k not in OUT:
            x = [run for run in lists(groups) if len(columns(run)) > 0]
            if x:
                data[k] = x
    family, best = lambda k: min(next((f for f in FAMILIES if k in f), {k})), {}
    for k in sorted(data, key=lambda k: (-sum(len(columns(r)) for r in data[k]), k)):
        best.setdefault(family(k), k)
    return {k: data[k] for k in sorted(best.values())}


def luck(a):
    """Full-ten columns, and the same after the numbers of each row change places within the row (broken cords stay)."""
    k, runs, draws, seed = a
    rng = random.Random(f"{k}{seed}")
    count = lambda rs: tuple(map(sum, zip(*[(sum(sum(c) % 10 == 0 for c in columns(r)), len(columns(r))) for r in rs])))
    real, fake = count(runs), []
    for _ in range(draws):
        mixed = []
        for run in runs:
            rows = []
            for r in run:
                at = [i for i, x in enumerate(r) if x is not None]
                new = list(r)
                for i, j in zip(at, rng.sample(at, len(at))):
                    new[i] = r[j]
                rows.append(new)
            mixed.append(rows)
        h, n = count(mixed)
        fake.append(h/n*real[1] if n else 0)                    # as a share, since the number of usable columns can change
    return k, real, fake


def verdict(results):
    real, fake = sum(r[0] for _, r, _ in results), [sum(x) for x in zip(*[f for *_, f in results])]
    return real, sum(fake)/len(fake), (1+sum(f >= real-1e-9 for f in fake))/(1+len(fake))


def outline():
    data = load()
    print(len(data), "khipus,", sum(len(r) for r in data.values()), "lists,", sum(len(columns(x)) for r in data.values() for x in r), "columns that can be added; rows in a list:", sorted({len(x) for r in data.values() for x in r}))


def plant(a):
    """On a share of the khipus each usable column gets a full-ten sum in 80% of cases."""
    data, share, seed = a
    rng, out, own = random.Random(seed), [], []
    for k, runs in data.items():
        marked = rng.random() < share
        if marked:
            new = []
            for run in runs:
                cols = [list(c) for c in zip(*run)]
                for c in cols:
                    if usable(c) and rng.random() < .8:
                        i = max(i for i, x in enumerate(c) if x)
                        c[i] += -sum(c) % 10
                new.append([list(r) for r in zip(*cols)])
            runs = new
        r = luck((k, runs, 100, seed))
        out.append(r)
        if marked:
            own.append(sum(f >= r[1][0]-1e-9 for f in r[2]) < 5)
    return share, verdict(out)[2] < .05, sum(own), len(own)


def power():
    data, got = load(), defaultdict(list)
    with Pool(6) as pool:
        for s, *x in pool.imap_unordered(plant, [(data, s, i) for s in (0, .05, .1, .2) for i in range(30)]):
            got[s].append(x)
    for s, x in sorted(got.items()):
        print(f"{s:.0%} of khipus: found by all together in {sum(q[0] for q in x)} of {len(x)} tries; alone {sum(q[1] for q in x)} of {sum(q[2] for q in x)}")


def test():
    data = load()
    with Pool(6) as pool:
        r = pool.map(luck, [(k, v, DRAWS, 1) for k, v in data.items()], 2)
    real, mean, p = verdict(r)
    print(f"{real} of {sum(x[1][1] for x in r)} columns add up to a full ten, {mean:.1f} after exchange, p {p:.4f}")
    alone = {k: (1+sum(x >= h[0]-1e-9 for x in f))/(1+len(f)) for k, h, f in r}
    ranked, hits = sorted(alone, key=alone.get), {k: h for k, h, _ in r}
    passed = max((i for i, k in enumerate(ranked, 1) if alone[k] <= .05*i/len(ranked)), default=0)
    print(f"alone p < 0.05 on {sum(v < .05 for v in alone.values())} of {len(ranked)}; pass BH 5%: {ranked[:passed]}")
    rest = [x for x in r if x[0] not in ranked[:3]]
    print(f"without the strongest three: {verdict(rest)[0]} against {verdict(rest)[1]:.1f}, p {verdict(rest)[2]:.4f}")
    for k in ranked[:10]:
        print(f"  {k:9} p {alone[k]:.4f}, {hits[k][0]} of {hits[k][1]} columns:", "; ".join(f"{len(run)} rows: "+" ".join(str(sum(c)) if usable(c) else "." for c in zip(*run)) for run in data[k])[:230])


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test}[stage]()
