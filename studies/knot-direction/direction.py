"""Does a change of knot direction mark a new part? Run: python studies/knot-direction/direction.py outline|power|test"""
import csv
import random
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

RULE_FROM = "HP037"
SIGNS = ("wider gap", "other colours", "opening returns", "knots at another height")
SIDE, NEAR, DRAWS = 3, 5, 4000                                  # cords alike on each side of a place; cords compared on each side


def alike(a, b):
    """Share of colours or numbers that two sets of cords have in common."""
    a, b = Counter(a), Counter(b)
    return sum((a & b).values())/max(1, sum((a | b).values()))


def read_knots():
    """{(khipu, cord): [(S or L, direction, decimal place, height)]}; the table writes 1S(4.0,S),100 or 3S(3.5,U,30)."""
    out = {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            found = re.findall(r"[\d.]+([SL])\(([\d.]+),(\w*)(?:\),|,)(\d+)", r["nudos"])
            out[r["kfg_id"] or r["kh_id"], r["cuerda"]] = [(t, w, 1 if t == "L" else 10**(len(v)-1), float(h)) for t, h, w, v in found]
    return out


def widths():
    """{khipu: ([cords in a group], [gap before a group])}"""
    db, groups, out = sqlite3.connect(f"file:{(turned.DATA / 'khipu.db').as_posix()}?mode=ro", uri=True), defaultdict(list), {}
    for k, a, b, n in db.execute("select m.INVESTIGATOR_NUM, g.START_POSITION, g.END_POSITION, count(*) from cord c join khipu_main m on m.KHIPU_ID=c.KHIPU_ID "
                                 "join cord_cluster g on g.CLUSTER_ID=c.CLUSTER_ID where c.CORD_LEVEL=1 and coalesce(c.CORD_CLASSIFICATION, '') not in ('M', 'T') "
                                 "group by g.CLUSTER_ID order by m.INVESTIGATOR_NUM, g.ORDINAL"):
        for name in k.replace(" ", "_").split("/"):
            groups[name].append((a, b, n))
    for k, v in groups.items():
        out[k] = [x[2] for x in v], [None]+[b[0]-a[1] if b[0] is not None and a[1] is not None else None for a, b in zip(v, v[1:])]
    return out


def places():
    """{khipu: [(between groups, direction changes, the four signs or None)]}"""
    knots, gaps, out = read_knots(), widths(), {}
    for k, groups in turned.load()[0].items():
        cords = [(c, i) for i, g in enumerate(groups) for c in g]
        colours, numbers = [c[1] for c, _ in cords], [c[2] for c, _ in cords]
        gap = gaps[k][1] if k in gaps and gaps[k][0] == [len(g) for g in groups] else [None]*len(groups)
        best = []
        for t in "SL":                                          # simple knots or long knots, whichever changes more often
            way = []
            for i, (c, _) in enumerate(cords):
                w = {x[1] for x in knots[k, c[0]] if x[0] == t}
                if len(w) == 1 and w <= {"S", "Z"}:
                    way.append((i, min(w)))
            rows = []
            for j in range(SIDE, len(way)-SIDE+1):
                a, b = {w for _, w in way[j-SIDE:j]}, {w for _, w in way[j:j+SIDE]}
                if len(a) == len(b) == 1:
                    last, first = way[j-1][0], way[j][0]
                    border = next((i for i in range(last+1, first+1) if cords[i][1] != cords[i-1][1]), None)
                    rows.append((border is not None, a != b, border or first))
            if sum(r[1] for r in rows) > sum(r[1] for r in best):
                best = rows
        out[k] = []
        for between, changes, at in best:
            before, after = range(max(0, at-NEAR), at), range(at, min(len(cords), at+NEAR))
            heights = []
            for side in (before, after):
                h = defaultdict(list)
                for i in side:
                    for _, _, q, x in knots[k, cords[i][0][0]]:
                        h[q].append(x)
                heights.append({q: median(x) for q, x in h.items()})
            shared = set(heights[0]) & set(heights[1])
            out[k].append((between, changes, (
                gap[cords[at][1]] if between else None,
                1-alike([colours[i] for i in before], [colours[i] for i in after]),
                alike(colours[:NEAR], [colours[i] for i in after])+alike([x for x in numbers[:NEAR] if x], [numbers[i] for i in after if numbers[i]]) if at >= NEAR else None,
                sum(abs(heights[0][q]-heights[1][q]) for q in shared)/len(shared) if shared else None)))
    return out


def data():
    """{sign: {khipu: [(ranks, changes)]}}: places between groups and inside groups apart, one khipu per family."""
    everything, family = places(), lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    out = {}
    for i, sign in enumerate(SIGNS):
        best = {}
        for k in sorted(everything, key=lambda k: (-len(everything[k]), k)):
            kinds = []
            for between in (True, False):
                v = [(s[i], c) for b, c, s in everything[k] if b == between and s[i] is not None]
                if len(v) >= 5 and 0 < sum(c for _, c in v) < len(v) and len({x for x, _ in v}) > 1:
                    order = sorted(x for x, _ in v)
                    rank = {x: (order.index(x)+(order.count(x)-1)/2)/len(v) for x in set(order)}
                    kinds.append(([rank[x] for x, _ in v], [c for _, c in v]))
            if kinds and k != RULE_FROM:
                best.setdefault(family(k), (k, kinds))
        out[sign] = dict(best.values())
    return out


def score(khipus, rng, draws):
    """Summed z of the ranks at the changes, each khipu on its own scale; luck: the changes are dealt out anew among places of the same kind."""
    real, fake, each = 0, [0]*draws, {}
    for k, kinds in khipus.items():
        mean = var = hit = 0
        luck = [0]*draws
        for ranks, changes in kinds:
            n, c, m = len(ranks), sum(changes), sum(ranks)/len(ranks)
            mean += c*m
            var += c*(n-c)/n*sum((r-m)**2 for r in ranks)/(n-1)
            hit += sum(r for r, x in zip(ranks, changes) if x)
            luck = [a+sum(rng.sample(ranks, c)) for a in luck]
        z, luck = (hit-mean)/var**.5, [(x-mean)/var**.5 for x in luck]
        real += z
        fake = [a+b for a, b in zip(fake, luck)]
        each[k] = z, (1+sum(x >= z-1e-9 for x in luck))/(1+draws), sum(sum(c) for _, c in kinds), sum(len(c) for _, c in kinds)
    return real/len(khipus)**.5, (1+sum(x >= real-1e-9 for x in fake))/(1+draws), each


def outline():
    for sign, khipus in data().items():
        n = [(sum(c), len(c)) for kinds in khipus.values() for _, c in kinds]
        print(f"{sign}: {len(khipus)} khipus, {sum(a for a, _ in n)} changes among {sum(b for _, b in n)} places")


def plant(a):
    """On a share of the khipus the changes fall on places of the upper half (by rank); on the others anywhere."""
    khipus, share, seed = a
    rng, fake = random.Random(seed), {}
    for k, kinds in khipus.items():
        marked, fake[k] = rng.random() < share, []
        for ranks, changes in kinds:
            n, c = len(ranks), sum(changes)
            order = sorted(range(n), key=lambda i: (ranks[i], rng.random()))
            hit = set(rng.sample(order[n//2:] if marked and c <= n-n//2 else order, c))
            fake[k].append((ranks, [i in hit for i in range(n)]))
    return share, score(fake, rng, 400)[1] < .0125


def power():
    with Pool(6) as pool:
        for sign, khipus in data().items():
            got = defaultdict(list)
            for s, ok in pool.imap_unordered(plant, [(khipus, s, i) for s in (0, .25, .5, 1) for i in range(60)]):
                got[s].append(ok)
            print(f"{sign}:", ", ".join(f"{s:.0%} of khipus {sum(v)}/60" for s, v in sorted(got.items())))


def test():
    for i, (sign, khipus) in enumerate(data().items()):
        z, p, each = score(khipus, random.Random(i), DRAWS)
        rank = sorted(each, key=lambda k: each[k][1])
        passed = max((j for j, k in enumerate(rank, 1) if each[k][1] <= .05*j/len(rank)), default=0)
        print(f"{sign}: {len(khipus)} khipus, z {z:.2f}, p {p:.4f}; alone p < 0.05 on {sum(e[1] < .05 for e in each.values())}, expected {.05*len(each):.1f}; pass BH 5% {rank[:passed]}")
        print(f"   without the strongest three p {score({k: khipus[k] for k in rank[3:]}, random.Random(i), DRAWS)[1]:.4f}; strongest", ", ".join(f"{k} p {each[k][1]:.4f} ({each[k][2]} of {each[k][3]})" for k in rank[:6]))


# >>> Added after the results
def after():
    """How strong, how steady, and does direction go with the colour of the single cord?"""
    global NEAR
    sys.path[:0] = [str(HERE.parent / d) for d in ("ur190-sections", "shared-blocks")]
    from blocks import KNOTTED
    def line(name, khipus):
        z, p, _ = score(khipus, random.Random(9), DRAWS)
        at = [r for kinds in khipus.values() for ranks, changes in kinds for r, c in zip(ranks, changes) if c]
        print(f"  {name}: {len(khipus)} khipus, {len(at)} changes, average rank {sum(at)/len(at):.0%} (luck about 50%), p {p:.4f}")
    for sign in (SIGNS[1], SIGNS[3]):
        print(sign)
        for near in (3, 5, 8):
            NEAR = near
            line(f"{near} cords on each side", data()[sign])
        NEAR = 5
        d = data()[sign]
        line("without khipus that have no decimal numbers", {k: v for k, v in d.items() if k not in KNOTTED})
        everything = places()
        for between in (True, False):
            part = {}
            for k in d:
                v = [(s[SIGNS.index(sign)], c) for b, c, s in everything[k] if b == between and s[SIGNS.index(sign)] is not None]
                if len(v) >= 5 and 0 < sum(c for _, c in v) < len(v) and len({x for x, _ in v}) > 1:
                    order = sorted(x for x, _ in v)
                    part[k] = [([(order.index(x)+(order.count(x)-1)/2)/len(v) for x, _ in v], [c for _, c in v])]
            line("only between groups" if between else "only inside groups", part)
    knots, groups = read_knots(), turned.load()[0]
    rng, total, fake, used = random.Random(3), 0, [0]*DRAWS, 0
    for k in data()[SIGNS[1]]:                                  # neighbours of one direction and of two: do cords of one colour share a direction beyond their place?
        cords = []
        for c in (c for g in groups[k] for c in g):
            w = {x[1] for x in knots[k, c[0]] if x[0] == "S"}
            if len(w) == 1 and w <= {"S", "Z"}:
                cords.append((c[1], min(w)))
        runs = [[i for i in range(j, min(j+8, len(cords)))] for j in range(0, len(cords), 8)]     # directions exchanged only among eight neighbours
        def same(ways):
            by = defaultdict(Counter)
            for (colour, _), w in zip(cords, ways):
                by[colour][w] += 1
            return sum(max(c.values()) for c in by.values())
        ways = [w for _, w in cords]
        if len(set(ways)) < 2:
            continue
        used += 1
        total += same(ways)
        for d in range(0, DRAWS, 8):
            w = ways[:]
            for r in runs:
                for i, x in zip(r, rng.sample([ways[i] for i in r], len(r))):
                    w[i] = x
            fake[d] += same(w)
    luck = fake[::8]
    print(f"Does one colour keep one direction beyond its place? {used} khipus: {total} cords follow the usual direction of their colour, by luck {sum(luck)/len(luck):.1f}, p {(1+sum(x >= total for x in luck))/(1+len(luck)):.4f}")
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
