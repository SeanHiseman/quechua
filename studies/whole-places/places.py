"""Are jumps in knot height as deep as whole decimal places? Run: python studies/whole-places/places.py cuts|outline|power|test"""
import json
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "knot-direction", "knot-height")]
from height import RULE_FROM, can_split, load, local, parts

LEFT_OUT = "UR1149"                                             # it raised the question
SEEN = {"UR022", "QU011", "QU013", "UR1109", "UR199"}           # their shifts in centimetres were published before
SIDE, WIDE, LEAST, DRAWS = 10, 20, 2, 10000                     # knotted cords on each side for the depth, and for the largest numbers; centimetres


def cuts():
    """The best cut of each khipu with p < 0.05, as in the knot-height study."""
    data = {k: g for k, g in load().items() if can_split(g) and k != RULE_FROM}
    with Pool(6) as pool:
        r = pool.map(parts, [(k, g, 1000, 1) for k, g in data.items()], 2)
    out = {k: s[2] for k, s, f in r if s[2] and (1+sum(x >= s[0]-1e-9 for x in f))/1001 < .05}
    (HERE / "cuts.json").write_text(json.dumps(out, indent=0, sort_keys=True), encoding="utf-8", newline="\n")
    print(len(out), "khipus with a jump")


def spacing(cords):
    """Typical distance in centimetres from one decimal place to the next on the same cord."""
    v = [c[3][q]-c[3][q*10] for c in cords for q in c[3] if q*10 in c[3]]
    return median(v) if len(v) >= 5 and median(v) > 0 else None


def longer(cords, at):
    """Digits of the largest number among the 20 knotted cords after a place, less the same before it."""
    a, b = (max((c[4] for c in part), default=1) for part in ([c for c in cords[:at] if c[3]][-WIDE:], [c for c in cords[at:] if c[3]][:WIDE]))
    return len(str(int(b)))-len(str(int(a)))


def sudden(a):
    """(khipu, spacing, sudden jumps [(depth, digits)], depths at quiet places). Sudden: two centimetres or more, and nine pairs in ten of the ten knotted cords
    on either side lie the same way. Jumps are ten knotted cords apart or more. Positive depth: the knots sit lower after the jump."""
    k, groups = a
    cords = [c for g in groups for c in g]
    space, knotted, at, quiet = spacing(cords), [i for i, c in enumerate(cords) if c[3]], {}, []
    for j in range(SIDE, len(knotted)-SIDE+1) if space else []:
        clean, depth = local(cords, knotted[j], SIDE)
        if abs(clean) >= .8 and abs(depth) >= LEAST and clean*depth > 0:
            at[j] = abs(clean), depth
        elif abs(clean) < .5:
            quiet.append(depth)
    found = []
    while at:                                                   # the cleanest place of each jump; the middle one where several are as clean
        top = max(c for c, _ in at.values())
        best = [j for j in at if at[j][0] == top]
        j = best[len(best)//2]
        found.append((at[j][1], longer(cords, knotted[j])))
        at = {i: x for i, x in at.items() if abs(i-j) >= SIDE}
    return k, space, found, quiet


def every():
    with Pool(6) as pool:
        got = pool.map(sudden, [(k, g) for k, g in load().items() if k not in (LEFT_OUT, RULE_FROM)], 4)
    return {k: (s, v, q) for k, s, v, q in got if v}


def coin(each, rng, draws):
    """(khipus, average agreement from 0 to 1, p): for each khipu as a whole a coin decides whether its jumps agree or disagree."""
    luck = [sum(x if rng.random() < .5 else -x for x in each) for _ in range(draws)]
    return len(each), (1+sum(each)/len(each))/2, (1+sum(x >= sum(each)-1e-9 for x in luck))/(1+draws)


def test1(khipus, rng, draws):
    """khipus: [(depths, spacing)]. Agreement: the depth lies within a quarter place of one, two, three ... places. Jumps of less than half a place are left out.
    Without a liking for whole numbers, half of the jumps agree, or fewer, because deeper jumps are rarer."""
    rows = [[abs(d)/s for d in v if abs(d) >= s/2] for v, s in khipus]
    return coin([sum(1 if abs(r-round(r)) <= .25 else -1 for r in v)/len(v) for v in rows if v], rng, draws)


def test2(khipus, rng, draws):
    """khipus: [[(depth, digits)]], jumps of at least half a place where the digits differ. Agreement: the knots sit lower on the side with the larger numbers."""
    return coin([sum(1 if d*n > 0 else -1 for d, n in v)/len(v) for v in khipus if v], rng, draws)


def differing(e):
    return [[(d, n) for d, n in v if n and abs(d) >= s/2] for s, v, _ in e.values()]


def outline():
    e = every()
    deep = [[d for d, _ in v if abs(d) >= s/2] for s, v, _ in e.values()]
    print(f"test 1: {sum(map(len, deep))} sudden jumps of at least half a place on {sum(map(bool, deep))} khipus; {sum(len(v) for _, v, _ in e.values())} of two centimetres or more on {len(e)}")
    print(f"test 2: {sum(map(len, differing(e)))} of them with larger numbers on one side, on {sum(map(bool, differing(e)))} khipus")


def plant(a):
    """First all depths are stretched at random, each by its own factor of up to 1.5, so that no whole numbers are left (or, with even, every jump of at least half a place
    gets any depth up to two and a half). Then some of these get the nearest whole number of places, plus the unrest at a quiet place of the same khipu."""
    e, share, even, seed = a
    rng, khipus = random.Random(seed), []
    for s, v, quiet in e.values():
        row = [s*.5*5**rng.random() if even and abs(d) >= s/2 else abs(d)*1.5**rng.uniform(-1, 1) for d, _ in v]
        khipus.append(([max(1, round(d/s))*s+rng.choice(quiet or [0]) if d >= s/2 and rng.random() < share else d for d in row], s))
    return (even, share), test1(khipus, rng, 400)[2] < .025


def power():
    e, got, rng = every(), defaultdict(list), random.Random(1)
    with Pool(6) as pool:
        for what, ok in pool.imap_unordered(plant, [(e, f, even, i) for even in (False, True) for f in (0, .25, .5, .75) for i in range(200)], 8):
            got[what].append(ok)
    for (even, share), v in sorted(got.items()):
        print(f"test 1{', depths spread evenly' if even else ''}, {share:.0%} of jumps whole places deep: found in {sum(v)/2:.0f} of 100")
    for share in (.5, .6, .7, .8):
        ok = [test2([[(1, 1 if rng.random() < share else -1) for _ in v] for v in differing(e)], rng, 400)[2] < .025 for _ in range(200)]
        print(f"test 2, knots lower beside larger numbers at {share:.0%} of jumps: found in {sum(ok)/2:.0f} of 100")


def test():
    e, at, data, rng = every(), json.loads((HERE / "cuts.json").read_text(encoding="utf-8")), load(), random.Random(1)
    cut = {}
    for k in at:
        cords = [c for g in data[k] for c in g]
        if k != LEFT_OUT and spacing(cords):
            cut[k] = spacing(cords), [(local(cords, at[k], SIDE)[1], longer(cords, at[k]))], []
    for name, use in (("COUNTED, all sudden jumps", e), ("without the khipus seen before", {k: v for k, v in e.items() if k not in SEEN}),
                      ("only khipus with a clear cut", {k: v for k, v in e.items() if k in at}), ("only the best cuts", cut)):
        khipus = [([d for d, _ in v], s) for s, v, _ in use.values()]
        spaces = [s for _, s in khipus]
        other = [test1([(v, s) for (v, _), s in zip(khipus, rng.sample(spaces, len(spaces)))], rng, 1)[1] for _ in range(1000)]
        print(f"{name}\n   test 1:", "{} khipus, {:.0%} near whole places, p {:.4f}".format(*test1(khipus, rng, DRAWS)), f"(with the spacing of other khipus {sum(other)/1000:.0%})")
        print("   test 2:", "{} khipus, knots lower beside the larger numbers {:.0%}, p {:.4f}".format(*test2(differing(use), rng, DRAWS)))
    steps = (0, .25, .5, .75, 1, 1.25, 1.5, 1.75, 2, 2.5, 99)
    for name, group in (("sudden jumps", e), ("best cuts", cut)):
        r = [abs(d)/s for s, v, _ in group.values() for d, _ in v]
        print(f"{name}, depth in places:", ", ".join(f"{a}-{b}: {sum(a <= x < b for x in r)}" for a, b in zip(steps, steps[1:])))


# >>> Added after the results
def near(a):
    """Share near whole places when some of the jumps are planted there."""
    e, share, even, seed = a
    global test1
    keep, got = test1, []
    test1 = lambda khipus, rng, draws: got.append(keep(khipus, rng, 1)[1]) or (0, 0, 1)
    plant(a)
    test1 = keep
    return share, even, got[0]


def after():
    e = every()
    real = test1([([d for d, _ in v], s) for s, v, _ in e.values()], random.Random(1), 1)[1]
    with Pool(6) as pool:
        got = pool.map(near, [(e, f, even, i) for even in (False, True) for f in (0, .1, .25, .5) for i in range(500)], 20)
    for even in (False, True):
        for f in (0, .1, .25, .5):
            v = [x for s, h, x in got if s == f and h == even]
            print(f"{'spread evenly, ' if even else ''}{f:.0%} whole: {sum(v)/len(v):.0%} near whole places on average; as low as the real {real:.0%} in {sum(x <= real for x in v)/5:.0f} of 100")
    k, space, jumps, _ = sudden((LEFT_OUT, load()[LEFT_OUT]))
    print(k, f"spacing {space} cm, sudden jumps in places:", [round(d/space, 2) for d, _ in jumps])
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"cuts": cuts, "outline": outline, "power": power, "test": test, "after": after}[stage]()
