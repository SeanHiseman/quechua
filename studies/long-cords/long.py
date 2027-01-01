"""Do unusually long cords hold sums of other cords? Run: python studies/long-cords/long.py outline|power|test"""
import csv
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

RULE_FROM = "AS156"
KNOWN = {"UR1149", "AS026B", "AS041", "AS050", "AS074", "UR1088", "UR1096", "UR1120", "UR1143", "UR1147", "UR1148", "UR1152", "UR1165", "AS170", "UR1175", "UR1176",
         "AS199", "AS207A", "UR149", "UR211"}                   # rows of totals known, and their lengths seen, in the total-rows study
FACTOR, SHARE, NEAR, DRAWS = 1.25, .15, 1.3, 2000


def load():
    """{khipu: [(name, colour, number, group, place, size of the group, long?)]}, one khipu per family, with 20 measured cords or more.
    Long: unbroken, at least 1.25 times the median of its khipu, and no more than 15% of its cords are."""
    length, best, out = {}, {}, {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            length[r["kfg_id"] or r["kh_id"], r["cuerda"]] = float(r["largo"] or 0) if r["terminacion"] == "K" else 0
    data = turned.load()[0]
    for k in sorted(data, key=lambda k: (-sum(map(len, data[k])), k)):
        best.setdefault(min(next((f for f in FAMILIES if k in f), {k})), k)
    for k in sorted(best.values()):
        known = [x for g in data[k] for c in g if (x := length.get((k, c[0]), 0))]
        if len(known) >= 20:
            usual = FACTOR*median(known)
            if 0 < sum(x >= usual for x in known) <= SHARE*len(known):
                out[k] = [(c[0], c[1], None if c[2] is None else int(c[2]), i, j, len(g), length.get((k, c[0]), 0) >= usual) for i, g in enumerate(data[k]) for j, c in enumerate(g)]
    return {k: v for k, v in out.items() if any(c[6] and (c[2] or 0) >= 10 for c in v)}


def sections(cords, skip):
    """Runs of cords [(first, last)] between natural borders: long cords, and groups of one cord unless more than three groups in ten are single cords."""
    sizes = [c[5] for c in cords if c[4] == 0]
    marker = sizes.count(1) <= .3*len(sizes)
    out, start = [], None
    for j in range(len(cords)+1):
        border = j == len(cords) or j in skip or marker and cords[j][5] == 1
        if border and start is not None:
            if sum(bool(c[2]) for c in cords[start:j]) >= 2:
                out.append((start, j))
            start = None
        elif not border and start is None:
            start = j
    return out


def sums(cords, i, skip, parts):
    """{sum: how} that end at natural borders. Added up are the rest of the cord's own group, the group before or after it, or one of the two nearest sections on each side:
    all cords, or those of its colour, or (sections) every n-th cord, if its own group has n cords. Two numbers or more; nothing if a cord among them has no known number."""
    _, colour, _, group, place, size, _ = cords[i]
    at = i-place
    units = [("rest of its group", at, at+size, 0)]
    if at:
        units.append(("group before", at-cords[at-1][5], at, 0))
    if at+size < len(cords):
        units.append(("group after", at+size, at+size+cords[at+size][5], 0))
    before, after = [x for x in parts if x[1] <= i], [x for x in parts if x[0] > i]
    units += [(f"section {n} {way}", *x, size) for way, v in (("before", before[::-1]), ("after", after)) for n, x in enumerate(v[:2], 1)]
    found = {}
    for name, a, b, wide in units:
        row = [cords[j] for j in range(a, b) if j != i and (j not in skip or not wide)]
        kinds = [("all", row), ("its colour", [c for c in row if c[1] == colour])]
        if wide > 1 and len(row) % wide == 0 and len(row) >= 2*wide:
            kinds.append((f"every {wide}th", row[place::wide]))
        for kind, v in kinds:
            v = [c[2] for c in v]
            if None not in v and sum(map(bool, v)) >= 2:
                found.setdefault(sum(v), f"{name}, {kind} ({sum(map(bool, v))} numbers)")
    return found


def check(cords, i, skip, parts):
    """(is its number such a sum?, the chance that a number like it would be one). Like it: up to 1.3 times larger or smaller, with as many zeros at the end."""
    v = cords[i][2]
    s = sums(cords, i, skip, parts)
    unit = 1
    while v % (unit*10) == 0:
        unit *= 10
    low, high = int(v/NEAR), int(v*NEAR)
    like = lambda u: high//u-(low-1)//u                         # multiples of u from low to high
    return v in s, sum(low <= x <= high and x % unit == 0 and x % (unit*10) > 0 for x in s)/(like(unit)-like(unit*10))


def khipu(a):
    """(khipu, real score, scores by luck, [(cord, hit, chance)] of the long cords, the same of the ordinary cords). Score: hits less chance, per long cord.
    Luck: the long cords keep their order but are moved along the khipu together."""
    k, cords, draws, seed, *fast = a
    rng = random.Random(f"{k}{seed}")
    can = [i for i, c in enumerate(cords) if (c[2] or 0) >= 10]
    always = {i for i, c in enumerate(cords) if c[6] and (c[2] or 0) < 10}
    marks = [n for n, i in enumerate(can) if cords[i][6]]
    memo = {}

    def score(move):
        if move not in memo:
            chosen = [can[(n+move) % len(can)] for n in marks]
            skip = always | set(chosen)
            parts = sections(cords, skip)
            memo[move] = [(i, *check(cords, i, skip, parts)) for i in chosen]
        return sum(h-q for _, h, q in memo[move])/len(marks)
    real = score(0)
    luck = [score(rng.randrange(len(can))) for _ in range(draws)]
    if fast:
        return k, real, luck
    long = always | {can[n] for n in marks}
    return k, real, luck, memo[0], [(i, *check(cords, i, long | {i}, sections(cords, long | {i}))) for i in can if not cords[i][6]]


def together(got):
    real = sum(r for _, r, *_ in got)
    luck = [sum(x) for x in zip(*(g[2] for g in got))]
    return real/len(got), sum(luck)/len(luck)/len(got), (1+sum(x >= real-1e-9 for x in luck))/(1+len(luck))


def alone(long, other):
    """Chance of as many hits on the long cords of one khipu. If its ordinary cords hit more often than chance, the chance is raised as much."""
    more = max(1, (1+sum(h for _, h, _ in other))/(1+sum(q for *_, q in other)))
    spread = [1.0]
    for _, _, q in long:
        q = min(1, q*more)
        spread = [a*(1-q)+b*q for a, b in zip(spread+[0], [0]+spread)]
    return sum(spread[sum(h for _, h, _ in long):])


def outline():
    data = load()
    n = [sum(c[6] and (c[2] or 0) >= 10 for c in v) for k, v in data.items() if k != RULE_FROM]
    print(f"{sum(n)} long cords with a number of 10 or more on {len(n)} khipus; {sum(k in KNOWN for k in data)} of these khipus have known rows of totals")
    _, real, _, long, other = khipu((RULE_FROM, data[RULE_FROM], 1, 1))
    print(f"{RULE_FROM}, the model: {sum(h for _, h, _ in long)} of {len(long)} long cords hold sums, by chance {sum(q for *_, q in long):.1f}, p {alone(long, other):.5f}; ordinary cords {sum(h for _, h, _ in other)} of {len(other)}, by chance {sum(q for *_, q in other):.1f}")


def plant(a):
    """On some khipus half of the long cords get a sum that they could hold; with 0 the khipus are as they are, but with the long cords moved along at random."""
    data, share, seed = a
    rng, got = random.Random(seed), []
    for k, cords in data.items():
        can = [i for i, c in enumerate(cords) if (c[2] or 0) >= 10]
        move, marks = rng.randrange(len(can)), {i for i in can if cords[i][6]}
        chosen = {can[(n+move) % len(can)] for n, i in enumerate(can) if i in marks}
        fake = [(*c[:6], i in chosen if i in can else c[6]) for i, c in enumerate(cords)]
        if rng.random() < share:
            skip = {i for i, c in enumerate(fake) if c[6]}
            parts = sections(fake, skip)
            new = {i: rng.choice(v) for i in chosen if rng.random() < .5 and (v := [x for x in sums(fake, i, skip, parts) if x >= 10])}
            fake = [(*c[:2], new.get(i, c[2]), *c[3:]) for i, c in enumerate(fake)]
        got.append(khipu((k, fake, 200, seed, True)))
    return share, together(got)[2] < .05


def power():
    data, got = {k: v for k, v in load().items() if k != RULE_FROM}, defaultdict(list)
    with Pool(6) as pool:
        for share, ok in pool.imap_unordered(plant, [(data, f, i) for f in (0, .05, .1, .2) for i in range(60)], 2):
            got[share].append(ok)
    for share, v in sorted(got.items()):
        print(f"long cords hold sums on {share:.0%} more khipus: found in {sum(v)} of {len(v)}")


def test():
    data = load()
    with Pool(6) as pool:
        got = pool.map(khipu, [(k, v, DRAWS, 1) for k, v in data.items() if k != RULE_FROM], 2)
    for name, use in (("COUNTED", got), ("without the khipus with known rows of totals", [g for g in got if g[0] not in KNOWN])):
        long, other = [x for g in use for x in g[3]], [x for g in use for x in g[4]]
        real, luck, p = together(use)
        print(f"{name}: {len(use)} khipus; hits above chance per long cord {real:+.3f}, by luck {luck:+.3f}, p {p:.4f}")
        print(f"   long cords {sum(h for _, h, _ in long)} of {len(long)} ({sum(h for _, h, _ in long)/len(long):.1%}), by chance {sum(q for *_, q in long):.1f}; ordinary cords {sum(h for _, h, _ in other)} of {len(other)} ({sum(h for _, h, _ in other)/len(other):.1%}), by chance {sum(q for *_, q in other):.1f}")
    pairs = []                                                  # not counted: each long cord against the four ordinary cords of its khipu with the nearest numbers, at most twice as large or small
    for k, _, _, long, other in got:
        v = lambda i: data[k][i][2]
        for i, h, q in long:
            like = sorted((x for x in other if v(i)/2 <= v(x[0]) <= v(i)*2), key=lambda x: abs(v(x[0])-v(i)))[:4]
            if like:
                pairs.append((h-q, sum(a-b for _, a, b in like)/len(like)))
    print(f"   numbers of like size ({len(pairs)} long cords): hits above chance {sum(a for a, _ in pairs)/len(pairs):+.3f} on long cords, {sum(b for _, b in pairs)/len(pairs):+.3f} on ordinary ones")
    order = sorted((alone(long, other), k, long) for k, _, _, long, other in got)
    passed = max((n for n, (p, *_) in enumerate(order, 1) if p <= .05*n/len(order)), default=0)
    print(f"khipus that pass alone after correction: {passed}; p < 0.05 on {sum(p < .05 for p, *_ in order)} of {len(order)}")
    for p, k, long in order[:12]:
        skip = {i for i, c in enumerate(data[k]) if c[6]}
        parts = sections(data[k], skip)
        print(f"   {k} p {p:.4f}, {sum(h for _, h, _ in long)} of {len(long)}:", "; ".join(f"{data[k][i][0]} = {data[k][i][2]}: {sums(data[k], i, skip, parts)[data[k][i][2]]}" for i, h, _ in long if h))


# >>> Added after the results
def after():
    """Where are the sums on ordinary cords, and what do the long cords with sums look like?"""
    data = load()
    places = next((HERE.parents[2] / "datasets").glob("what-the-khipus-add-up-to-689/extracted/*/*/analisis/datos/quipus.csv"))
    with places.open(encoding="utf-8-sig") as f:
        where = {r["kfg"]: r["procedencia"] for r in csv.DictReader(f)}
    with Pool(6) as pool:
        got = pool.map(khipu, [(k, v, 1, 1) for k, v in data.items() if k != RULE_FROM], 2)
    kinds, rows, spot = defaultdict(int), [], defaultdict(lambda: [0, 0])
    for k, _, _, long, other in got:
        hit, due = sum(h for _, h, _ in other), sum(q for *_, q in other)
        rows.append((hit-due, hit, due, len(other), k))
        skip = {i for i, c in enumerate(data[k]) if c[6]}
        for i, h, q in other:
            place, size = data[k][i][4:6]
            at = "single cord" if size == 1 else "first of its group" if place == 0 else "last" if place == size-1 else "in between"
            spot[at][0] += h
            spot[at][1] += q
            if h:
                how = sums(data[k], i, skip | {i}, sections(data[k], skip | {i}))[data[k][i][2]]
                kinds[how.split(" (")[0]] += 1
    rows.sort(reverse=True)
    print("ordinary cords, most above chance:", "; ".join(f"{k} ({where.get(k, '?')}) {h} of {n}, by chance {d:.1f}" for _, h, d, n, k in rows[:12]))
    print("   without the first five khipus:", sum(r[1] for r in rows[5:]), "sums, by chance", round(sum(r[2] for r in rows[5:]), 1))
    print("   places:", "; ".join(f"{at} {h}, by chance {q:.1f}" for at, (h, q) in spot.items()))
    print("   kinds:", dict(sorted(kinds.items(), key=lambda x: -x[1])))
    for k, _, _, long, _ in got:
        for i, h, _ in long:
            if h:
                c = data[k][i]
                print(f"   long: {k} ({where.get(k, '?')}) {c[0]} = {c[2]}, its group:", [x[2] for x in data[k] if x[3] == c[3]])
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
