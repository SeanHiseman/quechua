"""Do jumps in knot height show khipus made in parts? Run: python studies/knot-height/height.py outline|power|test"""
import random
import sys
from bisect import bisect_left, bisect_right, insort
from collections import defaultdict
from math import comb
from multiprocessing import Pool
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "knot-direction")]
import turned
from direction import alike, read_knots, score, widths
from lists import FAMILIES

RULE_FROM = "HP037"
LEAST, CLEAN = 5, .8                                            # part A: cords with a decimal place on each side; part B: separation 0.8 = nine pairs in ten
SIDE, SHIFT = 10, 1.0                                           # part B: knotted cords on each side, and centimetres
SIGNS = ("wider gap", "other colours", "opening returns")
FULL = 2000


def load():
    """{khipu: [[(name, colour, number, {decimal place: height}, digits)]]} by group, one khipu per family, 20 knotted cords or more."""
    knots, out = read_knots(), {}
    for k, groups in turned.load()[0].items():
        rows = []
        for g in groups:
            row = []
            for c in g:
                h = {}
                for _, _, q, x in knots[k, c[0]]:
                    h.setdefault(q, x)
                row.append((c[0], c[1], c[2], {q: x for q, x in h.items() if x > 0}, max(h, default=0)))
            rows.append(row)
        if sum(bool(c[3]) for g in rows for c in g) >= 20:
            out[k] = rows
    family, best = lambda k: min(next((f for f in FAMILIES if k in f), {k})), {}
    for k in sorted(out, key=lambda k: (-sum(bool(c[3]) for g in out[k] for c in g), k)):
        best.setdefault(family(k), k)
    return {k: out[k] for k in sorted(best.values())}


def split(groups):
    """Best split of a khipu between two cords: (score, separation, cords before it). The score is the rank-sum z of all decimal places together;
    all places must move the same way. Heights are compared only between numbers with as many digits."""
    cords = [c for g in groups for c in g]
    right, left, seen = defaultdict(list), defaultdict(list), defaultdict(int)
    for c in cords:
        for q, h in c[3].items():
            right[q, c[4]].append(h)
    for v in right.values():
        v.sort()
    total = {q: sum(len(v) for (p, _), v in right.items() if p == q) for q in {q for q, _ in right}}
    won, pairs, var, best = defaultdict(int), defaultdict(int), defaultdict(float), (0, 0, 0)
    above = lambda v, h: len(v)-bisect_right(v, h)-bisect_left(v, h)       # how many are larger, less how many are smaller
    for at, c in enumerate(cords[:-1], 1):
        for q, h in c[3].items():
            r, l = right[q, c[4]], left[q, c[4]]
            n = len(r)+len(l)+1
            var[q] -= len(r)*len(l)*n/3
            del r[bisect_left(r, h)]
            won[q] += above(r, h)+above(l, h)
            pairs[q] += len(r)-len(l)
            insort(l, h)
            var[q] += len(r)*len(l)*n/3
            seen[q] += 1
        use = [q for q in seen if seen[q] >= LEAST and total[q]-seen[q] >= LEAST and pairs[q] > 0]
        if len(use) >= 2 and len({won[q] > 0 for q in use}) == 1:
            best = max(best, (abs(sum(won[q] for q in use))/sum(var[q] for q in use)**.5, abs(sum(won[q] for q in use))/sum(pairs[q] for q in use), at))
    return best


def parts(a):
    """Part A on one khipu: its best split and the best splits with the groups in another order."""
    k, groups, draws, seed = a
    rng = random.Random(f"{k}{seed}")
    return k, split(groups), [split(rng.sample(groups, len(groups)))[0] for _ in range(draws)]


def jumps(k, groups, gaps):
    """Part B: [(between groups, jump, signs)]. Heights are compared between cords of the same colour and number of digits, in the ten knotted cords on each side."""
    cords = [(c, i) for i, g in enumerate(groups) for c in g]
    knotted = [i for i, (c, _) in enumerate(cords) if c[3]]
    gap = gaps[k][1] if k in gaps and gaps[k][0] == [len(g) for g in groups] else [None]*len(groups)
    size = {}
    for j in range(SIDE, len(knotted)-SIDE+1):
        sides = [defaultdict(list), defaultdict(list)]
        for s, part in zip(sides, (knotted[j-SIDE:j], knotted[j:j+SIDE])):
            for i in part:
                c = cords[i][0]
                for q, h in c[3].items():
                    s[c[1], c[4], q].append(h)
        both = [(sides[0][s], sides[1][s]) for s in sides[0] if s in sides[1]]
        pairs = sum(len(a)*len(b) for a, b in both)
        if pairs >= 10:
            clean = sum((y > x)-(y < x) for a, b in both for x in a for y in b)/pairs
            shift = sum((median(b)-median(a))*len(a)*len(b) for a, b in both)/pairs
            size[j] = abs(clean) if abs(shift) >= SHIFT and clean*shift > 0 else 0
    found, left = set(), {j: s for j, s in size.items() if s >= CLEAN}
    near = set(left)
    while left:                                                 # the best place of each jump
        j = max(left, key=lambda j: (left[j], -j))
        found.add(j)
        left = {i: s for i, s in left.items() if abs(i-j) >= SIDE}
    rows = []
    for j in size:
        if j in near and j not in found:
            continue
        last, first = knotted[j-1], knotted[j]
        border = next((i for i in range(last+1, first+1) if cords[i][1] != cords[i-1][1]), None)
        at = border or first
        before, after = cords[max(0, at-SIDE):at], cords[at:at+SIDE]
        opening = [c for c, _ in cords[:SIDE]]
        rows.append((border is not None, j in found, (
            gap[cords[at][1]] if border else None,
            1-alike([c[1] for c, _ in before], [c[1] for c, _ in after]),
            alike([c[1] for c in opening], [c[1] for c, _ in after])+alike([c[2] for c in opening if c[2]], [c[2] for c, _ in after if c[2]]) if at >= 2*SIDE else None)))
    return rows


def one(a):
    return a[0], jumps(*a)


def signs():
    """{sign: {khipu: [(ranks, jumps)]}} for the score of the direction study."""
    gaps, out = widths(), {s: {} for s in SIGNS}
    with Pool(6) as pool:
        every = pool.map(one, [(k, g, {k: gaps[k]} if k in gaps else {}) for k, g in load().items() if k != RULE_FROM], 2)
    for k, rows in every:
        for i, sign in enumerate(SIGNS):
            kinds = []
            for between in (True, False):
                v = [(s[i], c) for b, c, s in rows if b == between and s[i] is not None]
                if len(v) >= 5 and 0 < sum(c for _, c in v) < len(v) and len({x for x, _ in v}) > 1:
                    order = sorted(x for x, _ in v)
                    rank = {x: (order.index(x)+(order.count(x)-1)/2)/len(v) for x in set(order)}
                    kinds.append(([rank[x] for x, _ in v], [c for _, c in v]))
            if kinds:
                out[sign][k] = kinds
    return out


def can_split(groups):
    """Enough cords with two decimal places for part A?"""
    n = defaultdict(int)
    for g in groups:
        for c in g:
            for q in c[3]:
                n[q] += 1
    return len(groups) >= 5 and sum(x >= 2*LEAST for x in n.values()) >= 2


def outline():
    data = {k: g for k, g in load().items() if can_split(g) and k != RULE_FROM}
    own = parts((RULE_FROM, load()[RULE_FROM], 2000, 1))
    print(f"A: {len(data)} khipus; HP037 itself: {own[1]}, p {(1+sum(x >= own[1][0] for x in own[2]))/2001:.4f}")
    for sign, khipus in signs().items():
        n = [(sum(c), len(c)) for kinds in khipus.values() for _, c in kinds]
        print(f"B, {sign}: {len(khipus)} khipus, {sum(a for a, _ in n)} jumps among {sum(b for _, b in n)} places")


def plant_part(a):
    """Groups in another order, and every knot after one border lower by so many centimetres. Found: p < 0.05."""
    k, groups, shift, seed = a
    rng = random.Random(f"{k}{seed}")
    groups = rng.sample(groups, len(groups))
    cut = rng.randint(len(groups)//4, len(groups)-max(1, len(groups)//4))
    groups = groups[:cut]+[[c[:3]+({q: h+shift for q, h in c[3].items()}, c[4]) for c in g] for g in groups[cut:]]
    _, real, luck = parts((k, groups, 100, seed))
    return shift, (1+sum(x >= real[0] for x in luck))/101 < .05


def plant_sign(a):
    khipus, share, seed = a
    rng, fake = random.Random(seed), {}
    for k, kinds in khipus.items():
        marked, fake[k] = rng.random() < share, []
        for ranks, changes in kinds:
            n, c = len(ranks), sum(changes)
            order = sorted(range(n), key=lambda i: (ranks[i], rng.random()))
            hit = set(rng.sample(order[n//2:] if marked and c <= n-n//2 else order, c))
            fake[k].append((ranks, [i in hit for i in range(n)]))
    return share, score(fake, rng, 300)[1] < .0125


def power():
    data = {k: g for k, g in load().items() if can_split(g) and k != RULE_FROM}
    some = random.Random(4).sample(sorted(data), 60)
    with Pool(6) as pool:
        got = defaultdict(list)
        for s, ok in pool.imap_unordered(plant_part, [(k, data[k], s, 1) for s in (0, 1, 2, 4) for k in some]):
            got[s].append(ok)
        print("A, knots moved by", ", ".join(f"{s} cm: found on {sum(v)} of {len(v)}" for s, v in sorted(got.items())))
        for sign, khipus in signs().items():
            got = defaultdict(list)
            for s, ok in pool.imap_unordered(plant_sign, [(khipus, s, i) for s in (0, .25, .5, 1) for i in range(60)]):
                got[s].append(ok)
            print(f"B, {sign}:", ", ".join(f"{s:.0%} of khipus {sum(v)}/60" for s, v in sorted(got.items())))


def test():
    data = {k: g for k, g in load().items() if can_split(g) and k != RULE_FROM}
    with Pool(6) as pool:
        r = pool.map(parts, [(k, g, FULL, 1) for k, g in sorted(data.items(), key=lambda x: -sum(map(len, x[1])))], 1)
    each = sorted(((1+sum(x >= s[0]-1e-9 for x in f))/(1+FULL), -s[0], k, s) for k, s, f in r)
    low = sum(e[0] < .05 for e in each)
    passed = max((j for j, e in enumerate(each, 1) if e[0] <= .05*j/len(each)), default=0)
    print(f"A: p < 0.05 on {low} of {len(each)} khipus, expected {.05*len(each):.1f}, p {sum(comb(len(each), i)*.05**i*.95**(len(each)-i) for i in range(low, len(each)+1)):.2g}; pass BH 5%: {passed}")
    for p, _, k, (z, clean, at) in each[:max(passed, 10)]:
        print(f"   {k}: z {z:.1f}, separation {clean:.2f} after cord {at} of {sum(map(len, data[k]))}, p {p:.4f}")
    for i, (sign, khipus) in enumerate(signs().items()):
        z, p, one = score(khipus, random.Random(i), 4000)
        rank = sorted(one, key=lambda k: one[k][1])
        less = score({k: khipus[k] for k in rank[3:]}, random.Random(i), 4000)[1] if len(rank) > 3 else None
        print(f"B, {sign}: {len(khipus)} khipus, z {z:.2f}, p {p:.4f}; without the strongest three p {less}; strongest", ", ".join(f"{k} {one[k][1]:.3f} ({one[k][2]} of {one[k][3]})" for k in rank[:5]))


# >>> Added after the results
# khipus that passed part A after correction, with a separation of 0.8 or more
CANDIDATES = ("AS008 UR022 UR1109 QU019 UR1175 UR267B UR199 UR1126 QU011 AS044 AS115 QU013 UR1152 UR086 UR208 UR1144 AS207A AS092 UR1088 KH0057 UR1149 AS075 "
              "QU015 UR1084 UR229 UR072 AS050 UR010 UR145 UR1176 UR026 AS171 HP051_B QU021 HP039").split()


def local(cords, at, n=10):
    """Separation and shift in centimetres between the n knotted cords before a cut and the n after it, numbers with as many digits compared."""
    sides = [defaultdict(list), defaultdict(list)]
    for s, part in zip(sides, ([c for c in cords[:at] if c[3]][-n:], [c for c in cords[at:] if c[3]][:n])):
        for c in part:
            for q, h in c[3].items():
                s[c[4], q].append(h)
    both = [(sides[0][s], sides[1][s]) for s in sides[0] if s in sides[1]]
    pairs = sum(len(a)*len(b) for a, b in both)
    return (sum((y > x)-(y < x) for a, b in both for x in a for y in b)/pairs, sum((median(b)-median(a))*len(a)*len(b) for a, b in both)/pairs) if pairs else (0, 0)


def after():
    """Each candidate: is the cut a jump or a drift, is it between groups, and do the tying of the cords and the knot direction break at the same cord?"""
    import csv
    data, knots, gaps, tied = load(), read_knots(), widths(), {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            tied[r["kfg_id"] or r["kh_id"], r["cuerda"]] = (r["union"][:1], float(r["largo"] or 0), r["terminacion"])
    jump, rng = 0, random.Random(5)
    between, due, traits = 0, 0, {"tying": [0, 0, 0], "direction": [0, 0, 0]}
    for k in CANDIDATES:
        groups = data[k]
        cords = [c for g in groups for c in g]
        edge = {sum(map(len, groups[:i])) for i in range(1, len(groups))}
        _, clean, at = split(groups)
        near, shift = local(cords, at)
        whole, far = local(cords, at, len(cords))
        sudden = near*whole > 0 and abs(near) >= CLEAN
        jump += sudden
        between += at in edge
        due += len(edge)/(len(cords)-1)
        row = []
        for name, f in (("tying", lambda c: tied[k, c[0]][0] if tied[k, c[0]][0] in "RV" else ""), ("direction", lambda c: next((w for t, w, *_ in knots[k, c[0]] if t == "S" and w in ("S", "Z")), ""))):
            v = [(i, f(c)) for i, c in enumerate(cords) if f(c)]
            kinds = sorted({w for _, w in v})
            if len(kinds) < 2 or min(sum(w == x for _, w in v) for x in kinds) < 5:
                row.append(f"{name} {kinds[0]+' throughout' if len(kinds) == 1 else 'nearly all one' if kinds else 'unknown'}")
                continue
            def differ(cut):
                a, b = [w == kinds[0] for i, w in v if i < cut], [w == kinds[0] for i, w in v if i >= cut]
                return abs(sum(a)/len(a)-sum(b)/len(b)) if len(a) >= 5 and len(b) >= 5 else None
            other = [x for x in (differ(c) for c in sorted(edge | {at})) if x is not None]
            real = differ(at)
            if real is not None:
                traits[name][0] += 1
                traits[name][1] += sum(x < real for x in other)/len(other)+sum(x == real for x in other)/2/len(other)
                traits[name][2] += real
                row.append(f"{name} {kinds[0]} {sum(w == kinds[0] for i, w in v if i < at)}/{sum(i < at for i, _ in v)} then {sum(w == kinds[0] for i, w in v if i >= at)}/{sum(i >= at for i, _ in v)}")
        size = [len(g) for g in groups]
        print(f"{k:8} cut after {at} of {len(cords)}{' between groups' if at in edge else ' inside a group'}; whole {whole:+.2f} {far:+.1f} cm; ten cords each side {near:+.2f} {shift:+.1f} cm {'JUMP' if sudden else 'gradual'}; {'; '.join(row)}")
    print(f"sudden on {jump} of {len(CANDIDATES)}; between groups {between}, by luck {due:.1f}")
    for name, (n, r, d) in traits.items():
        print(f"{name}: both kinds on {n} khipus; average rank of the cut among all cuts between groups {r/max(1, n):.0%} (luck 50%), average difference {d/max(1, n):.2f}")

def places(a):
    """Part B again for one khipu, with the number of compared pairs and the mean of both sides kept: [(between groups, jump, pairs, colours not shared)]."""
    k, groups = a
    cords = [(c, i) for i, g in enumerate(groups) for c in g]
    knotted, size = [i for i, (c, _) in enumerate(cords) if c[3]], {}
    for j in range(SIDE, len(knotted)-SIDE+1):
        sides = [defaultdict(list), defaultdict(list)]
        for s, part in zip(sides, (knotted[j-SIDE:j], knotted[j:j+SIDE])):
            for i in part:
                for q, h in cords[i][0][3].items():
                    s[cords[i][0][1], cords[i][0][4], q].append(h)
        both = [(sides[0][s], sides[1][s]) for s in sides[0] if s in sides[1]]
        pairs = sum(len(a)*len(b) for a, b in both)
        if pairs >= 10:
            clean = sum((y > x)-(y < x) for a, b in both for x in a for y in b)/pairs
            shift = sum((median(b)-median(a))*len(a)*len(b) for a, b in both)/pairs
            size[j] = (abs(clean) if abs(shift) >= SHIFT and clean*shift > 0 else 0), pairs
    found, left = set(), {j: s for j, (s, _) in size.items() if s >= CLEAN}
    near = set(left)
    while left:
        j = max(left, key=lambda j: (left[j], -j))
        found.add(j)
        left = {i: s for i, s in left.items() if abs(i-j) >= SIDE}
    rows = []
    for j, (_, pairs) in size.items():
        if j not in near or j in found:
            last, first = knotted[j-1], knotted[j]
            border = next((i for i in range(last+1, first+1) if cords[i][1] != cords[i-1][1]), None)
            at = border or first
            rows.append((border is not None, j in found, pairs, 1-alike([c[1] for c, _ in cords[max(0, at-SIDE):at]], [c[1] for c, _ in cords[at:at+SIDE]])))
    return k, rows


def ranked(v):
    order = sorted(x for x, _ in v)
    rank = {x: (order.index(x)+(order.count(x)-1)/2)/len(v) for x in set(order)}
    return [rank[x] for x, _ in v], [c for _, c in v]


def fair():
    """Few shared colours mean few pairs, and few pairs reach a clean separation more easily. So: compare jumps with places that have about as many pairs."""
    sys.path[:0] = [str(HERE.parent / d) for d in ("ur190-sections", "shared-blocks")]
    from blocks import KNOTTED
    with Pool(6) as pool:
        every = dict(pool.map(places, [(k, g) for k, g in load().items() if k != RULE_FROM], 2))
    jump, other = [r[2] for v in every.values() for r in v if r[1]], [r[2] for v in every.values() for r in v if not r[1]]
    print(f"pairs compared, median: at jumps {median(jump)}, elsewhere {median(other)}")
    for name, bins, keep, only in (("as in the test", 1, lambda k: True, None), ("matched by pairs, 4 classes", 4, lambda k: True, None), ("matched by pairs, 8 classes", 8, lambda k: True, None),
                                   ("8 classes, without khipus that have no decimal numbers", 8, lambda k: k not in KNOTTED, None),
                                   ("8 classes, only between groups", 8, lambda k: True, True), ("8 classes, only inside groups", 8, lambda k: True, False)):
        khipus = {}
        for k, rows in every.items():
            kinds = []
            for between in (True, False) if only is None else (only,):
                v = sorted((r for r in rows if r[0] == between), key=lambda r: r[2])
                for b in range(bins):
                    w = [(r[3], r[1]) for r in v[len(v)*b//bins:len(v)*(b+1)//bins]]
                    if len(w) >= 5 and 0 < sum(c for _, c in w) < len(w) and len({x for x, _ in w}) > 1:
                        kinds.append(ranked(w))
            if kinds and keep(k):
                khipus[k] = kinds
        z, p, _ = score(khipus, random.Random(7), 4000)
        at = [r for kinds in khipus.values() for ranks, c in kinds for r, x in zip(ranks, c) if x]
        print(f"  colours, {name}: {len(khipus)} khipus, {len(at)} jumps, z {z:.2f}, p {p:.4f}")
    data, kept = load(), 0
    print("part A, only cords of one colour compared, whole khipu on each side of the cut:")
    for k in CANDIDATES:
        cords = [c for g in data[k] for c in g]
        at = split(data[k])[2]
        sides = [defaultdict(list), defaultdict(list)]
        for i, c in enumerate(cords):
            for q, h in c[3].items():
                sides[i >= at][c[1], c[4], q].append(h)
        both = {s: (sides[0][s], sides[1][s]) for s in sides[0] if s in sides[1]}
        pairs = sum(len(a)*len(b) for a, b in both.values())
        clean = sum((y > x)-(y < x) for a, b in both.values() for x in a for y in b)/pairs if pairs else 0
        cm = {}
        for q in sorted({s[2] for s in both}):
            v = [(median(b)-median(a), len(a)*len(b)) for s, (a, b) in both.items() if s[2] == q]
            cm[q] = round(sum(x*n for x, n in v)/sum(n for _, n in v), 1)
        kept += pairs >= 25 and abs(clean) >= CLEAN
        print(f"  {k}: {pairs} pairs, separation {clean:+.2f}, shift by decimal place {cm}")
    print(f"  separation 0.8 or more with 25 pairs or more: {kept} of {len(CANDIDATES)}")

# ends of the parts the Aschers describe in their databook, as main cords counted here; read only after the cuts were known. UR1152: parts 4 and 5 left out
DESCRIBED = {"UR1109": [48, 103, 153, 203, 228, 261], "UR1149": [10, 68], "UR1152": [9, 24, 44], "AS044": [42, 57], "UR1126": [66, 97]}


def aschers():
    data, off = load(), [1.0]
    for k, ends in DESCRIBED.items():
        n, at = sum(map(len, data[k])), split(data[k])[2]
        luck = len(ends)/(n-1)
        off = [a*(1-luck)+b*luck for a, b in zip(off+[0], [0]+off)]
        print(f"{k}: cut after cord {at}, parts end after {ends}; nearest {min((abs(at-e) for e in ends))} cords away; luck for an exact hit {luck:.3f}")
    print(f"two exact hits or more by luck: p {sum(off[2:]):.4f}")

def joins(quipus, grupos):
    """Khipus whose main cord changes colour: how many cords lie between the change and the cut? Needs quipus.csv and grupos.csv of What the khipus add up to."""
    import csv
    import re
    data, place = load(), defaultdict(list)
    with open(grupos, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["pos_cm"] and r["desde"].isdigit():
                place[r["kfg"]].append((int(r["desde"]), int(r["hasta"]), float(r["pos_cm"])))
    near, chance = [], []
    with open(quipus, encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k, change = r["kfg"], [float(x) for x in re.findall(r"-([\d.]+)\)/", r["pc_color"])]
            if k not in data or k == RULE_FROM or not can_split(data[k]) or not any(change):
                continue
            names = [c[0] for g in data[k] for c in g]
            at = {n: next((x for a, b, x in place[k] if a <= int(n[1:]) <= b), None) for n in names if n[1:].isdigit()}
            n, cut = len(names), split(data[k])[2]
            edges = sorted({e for e in (sum(at.get(x) is not None and at[x] <= q for x in names) for q in change) if 0 < e < n})
            if not edges:
                continue
            d = min(abs(cut-e) for e in edges)
            luck = sum(min(abs(x-e) for e in edges) <= d for x in range(1, n))/(n-1)
            near.append(d)
            chance.append(luck)
            print(f"{k}: main cord changes colour after cord {edges}, cut after {cut} of {n}: {d} cords apart; a random cut comes as close {luck:.1%} of the time{' (candidate)' if k in CANDIDATES else ''}")
    rng = random.Random(8)
    total = sum(chance)
    fake = [sum(rng.random() for _ in chance) for _ in range(20000)]
    print(f"all {len(chance)} together: average {total/len(chance):.0%}, luck 50%, p {(1+sum(x <= total for x in fake))/20001:.4f}")
# <<<


if __name__ == "__main__":
    if sys.argv[1:2] == ["joins"]:
        sys.exit(joins(*sys.argv[2:4]))
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after, "fair": fair, "aschers": aschers}[stage]()
