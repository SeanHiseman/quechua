"""Does UR166 balance, and do other khipus? Run: python studies/ur166-balance/balance.py outline|power|test"""
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

RULE_FROM, SEEN = "UR166", {"QU009"}                            # QU009: the one cord known to fit both sides
NEAR, GROUPS, LEAST, DRAWS = 1.3, 3, 20, 10000


def load():
    """{khipu: [[number or None]]} by group, one khipu per family."""
    data, best = turned.load()[0], {}
    for k in sorted(data, key=lambda k: (-sum(map(len, data[k])), k)):
        best.setdefault(min(next((f for f in FAMILIES if k in f), {k})), k)
    return {k: [[None if c[2] is None else int(c[2]) for c in g] for g in data[k]] for k in sorted(best.values())}


def side(groups, i, step):
    """[(sum, numbers)] of the nearest one, two and three groups on one side of a single cord. Other single cords are passed over; an unknown number ends the list."""
    out, numbers, j = [], [], i+step
    while 0 <= j < len(groups) and len(out) < GROUPS:
        if len(groups[j]) > 1:
            if None in groups[j]:
                break
            numbers = numbers+[x for x in groups[j] if x]
            if len(numbers) >= 2:
                out.append((sum(numbers), sorted(numbers)))
        j += step
    return out


def single(groups):
    """[(number, sums before, sums after)] for every single cord of 10 or more."""
    return [(g[0], side(groups, i, -1), side(groups, i, 1)) for i, g in enumerate(groups) if len(g) == 1 and (g[0] or 0) >= 10]


def off(v):
    """One knot more or less, at any decimal place of the number."""
    return [s*10**k for k in range(len(str(v))) for s in (1, -1)]


def chance(v, totals, steps):
    """How many numbers like v would fit one of the totals with one of these differences? Like it: up to 1.3 times larger or smaller, with as many zeros at the end."""
    unit = 1
    while v % (unit*10) == 0:
        unit *= 10
    low, high = int(v/NEAR), int(v*NEAR)
    like = lambda u: high//u-(low-1)//u
    fits = {t-d for t in totals for d in steps}
    return sum(low <= x <= high and x % unit == 0 and x % (unit*10) > 0 for x in fits)/(like(unit)-like(unit*10))


def both(groups):
    """Test 1: [(cord, fits the other side?, chance)] for single cords that fit one side exactly. The other side must hold different numbers."""
    out = []
    for v, before, after in single(groups):
        for one, other in ((before, after), (after, before)):
            own = next((n for t, n in one if t == v), None)
            if own:
                totals = [t for t, n in other if n != own]
                if totals:
                    out.append((v, any(t-v in [0, *off(v)] for t in totals), chance(v, totals, [0, *off(v)])))
                break
    return out


def missed(groups):
    """Test 2: [(cord, one knot off?, chance)] for single cords that fit neither side exactly."""
    out = []
    for v, before, after in single(groups):
        totals = {t for t, _ in before+after}
        if totals and v not in totals:
            out.append((v, any(t-v in off(v) for t in totals), chance(v, totals, off(v))))
    return out


def equal(groups, steps=lambda v: [0]):
    """Test 3: neighbouring groups (single cords passed over) with equal totals, of which no more than half the numbers are the same."""
    hits = 0
    big = [[x for x in g if x] if None not in g else None for g in groups if len(g) > 1]
    for a, b in zip(big, big[1:]):
        if a and b and min(len(a), len(b)) >= 2 and min(sum(a), sum(b)) >= LEAST and sum(a)-sum(b) in steps(max(sum(a), sum(b))):
            hits += 2*sum((Counter(a) & Counter(b)).values()) <= min(len(a), len(b))
    return hits


def luck(rows):
    """(hits, expected by chance, chance of as many)"""
    spread = [1.0]
    for _, _, q in rows:
        spread = [a*(1-q)+b*q for a, b in zip(spread+[0], [0]+spread)]
    n = sum(h for _, h, _ in rows)
    return n, sum(q for *_, q in rows), sum(spread[n:])


def shuffled(data, rng, draws, steps=lambda v: [0]):
    """Test 3: the groups of each khipu in another order."""
    use = {k: [g for g in v if len(g) > 1] for k, v in data.items()}
    use = {k: v for k, v in use.items() if len(v) >= 3}
    real = sum(equal(v, steps) for v in use.values())
    fake = [sum(equal(rng.sample(v, len(v)), steps) for v in use.values()) for _ in range(draws)]
    return real, sum(fake)/draws, (1+sum(x >= real for x in fake))/(1+draws), len(use)


def pairs(groups):
    """Test 3, second kind of luck: [(total, equal?, chance)] for neighbouring groups, as if each total were any number like it."""
    big = [g for g in groups if len(g) > 1]
    out = []
    for a, b in zip(big, big[1:]):
        if None not in a+b and min(sum(map(bool, a)), sum(map(bool, b))) >= 2 and min(sum(a), sum(b)) >= LEAST:
            x, y = [n for n in a if n], [n for n in b if n]
            if 2*sum((Counter(x) & Counter(y)).values()) <= min(len(x), len(y)):
                out.append((sum(a), sum(a) == sum(b), chance(sum(a), {sum(b)}, [0])))
    return out


def others():
    return {k: v for k, v in load().items() if k != RULE_FROM}


def outline():
    data = others()
    for name, f in (("test 1, cords that fit one side and can fit the other", both), ("test 2, cords that fit neither side exactly", missed), ("test 3, neighbouring groups with different numbers", pairs)):
        rows = [(k, x) for k, v in data.items() if k not in SEEN or f != both for x in f(v)]
        print(f"{name}: {len(rows)} on {len({k for k, _ in rows})} khipus; fits expected by chance {sum(x[2] for _, x in rows):.1f}")


def power():
    data, rng = others(), random.Random(1)
    for name, f in (("test 1", both), ("test 2", missed), ("test 3", pairs)):
        rows = [x for k, v in data.items() if k not in SEEN or f != both for x in f(v)]
        enough = next(n for n in range(len(rows)+1) if luck([(0, i < n, q) for i, (*_, q) in enumerate(rows)])[2] < .05/3)
        for share in (0, .02, .05, .1, .2):
            ok = [sum(rng.random() < q or rng.random() < share for *_, q in rows) >= enough for _ in range(300)]
            print(f"{name}, true fits added on {share:.0%}: found in {sum(ok)/3:.0f} of 100")


def test():
    data, rng = others(), random.Random(2)
    for name, f in (("TEST 1, both sides", both), ("TEST 2, one knot off", missed), ("TEST 3, equal neighbours", pairs)):
        rows = [(k, x) for k, v in data.items() if k not in SEEN or f != both for x in f(v)]
        print(f"{name}: {{}} of {len(rows)}, by chance {{:.1f}}, p {{:.4f}}".format(*luck([x for _, x in rows])), "|", "; ".join(f"{k} {x[0]} (chance {x[2]:.3f})" for k, x in rows if x[1]))
    print("TEST 3, groups in another order: {} by luck {:.1f}, p {:.4f} ({} khipus)".format(*shuffled(data, rng, DRAWS)))
    print("   not counted, one knot off: {} by luck {:.1f}, p {:.4f} ({} khipus)".format(*shuffled(data, rng, 2000, off)))
    rows = both(load()[RULE_FROM])
    print(f"{RULE_FROM} itself:", rows, "p {2:.4f}".format(*luck(rows)))


# >>> Added after the results
def after():
    """Does a total stand nearer to the group it adds up? One total and the nearest group on each side, all khipus with positions."""
    import csv
    path = next((HERE.parents[2] / "datasets").glob("what-the-khipus-add-up-to-689/extracted/*/*/analisis/datos/grupos.csv"))
    at = {}
    with path.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            at.setdefault(r["kfg"], []).append((float(r["pos_cm"]) if r["pos_cm"] else None, int(r["hasta"])-int(r["desde"])+1))
    seen = {"nearer": [], "farther": [], "same": []}
    for k, groups in load().items():
        if [n for _, n in at.get(k, [])] != [len(g) for g in groups]:
            continue
        for i, g in enumerate(groups):
            if len(g) == 1 and (g[0] or 0) >= 10:
                sides = {}
                for step in (-1, 1):
                    j = i+step
                    while 0 <= j < len(groups) and len(groups[j]) == 1:
                        j += step
                    if 0 <= j < len(groups) and None not in (at[k][i][0], at[k][j][0]):
                        sides[step] = abs(at[k][j][0]-at[k][i][0]), None not in groups[j] and sum(map(bool, groups[j])) >= 2 and sum(groups[j]) == g[0]
                if len(sides) == 2 and sides[-1][1] != sides[1][1]:
                    own, other = (sides[-1], sides[1]) if sides[-1][1] else (sides[1], sides[-1])
                    seen["nearer" if own[0] < other[0] else "farther" if own[0] > other[0] else "same"].append((k, g[0]))
    for name, v in seen.items():
        print(f"total {name}: {len(v)} on {len({k for k, _ in v})} khipus", v)
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
