"""Are rows of totals tied differently from other rows? Run: python studies/total-rows/rows.py outline|power|test"""
import csv
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "knot-direction")]
import turned
from direction import read_knots, score

# {khipu: (rows of totals, rows they add up)}, counted as groups in our data. From the Aschers' notes; UR149 and UR211 from our own search for exact sums.
TOTALS = {
    "AS026B": ([1], range(3, 11)), "AS041": ([1], range(2, 10)), "AS050": ([1, 2, 3], range(4, 18)), "AS074": ([1], range(14, 22)),
    "UR1088": ([2, 14], [*range(3, 14), *range(15, 24)]), "UR1096": ([13], [7, 9, 11]), "UR1120": ([1], range(2, 5)), "UR1143": ([1], range(2, 6)),
    "UR1147": ([1], range(2, 10)), "UR1148": ([1, 2], range(3, 11)), "UR1152": ([6, 7, 8, 15, 16, 17, 18], [*range(9, 15), *range(19, 25)]),
    "AS156": ([1, 2, 3], [*range(4, 18), *range(19, 33)]), "UR1165": ([1], range(2, 7)), "AS170": ([2], [*range(3, 10), *range(11, 18)]),
    "UR1175": ([22, 23, 24], range(25, 46)), "UR1176": ([3, 5], [7, 9, 11, 13, 14, 16, 18, 20, 22, 24, 26]), "AS199": ([9], [3, 11]),
    "AS207A": ([11], [14, 16, 18, 20, 22, 24, 26, 28, 31]), "UR149": ([26], range(28, 31)), "UR211": ([18], range(12, 16))}
RULE_FROM = {"UR1149": ([1, 2, 3], range(4, 26))}
COUNTED, LOOSE = ("knot height", "cord length"), "knot height, any digits"
NEAR, DRAWS = 6, 4000                                           # rows compared with each row


def load():
    """{khipu: [[{trait: {what is compared: value}}]]}: cords of one colour are compared, heights also by decimal place and number of digits."""
    knots, more = read_knots(), {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            more[r["kfg_id"] or r["kh_id"], r["cuerda"]] = float(r["largo"] or 0), r["terminacion"], r["union"][:1]
    out = {}
    for k, groups in turned.load()[0].items():
        if k in TOTALS or k in RULE_FROM:
            out[k] = []
            for g in groups:
                row = []
                for name, colour, *_ in g:
                    long, end, tied = more[k, name]
                    v = knots[k, name]
                    digits, ways = max((q for _, _, q, _ in v), default=0), {w for t, w, *_ in v if t == "S"}
                    row.append({"knot height": {(colour, digits, q): h for _, _, q, h in v if h > 0}, LOOSE: {(colour, q): h for _, _, q, h in v if h > 0},
                                "cord length": {colour: long} if long and end == "K" else {}, "tying": tied if tied in ("R", "V") else "", "knot direction": min(ways) if ways in ({"S"}, {"Z"}) else ""})
                out[k].append(row)
    return out


def differ(row, others, trait):
    """How far a row stands apart from other rows: rank-sum z over all that can be compared, without sign, and the mean difference."""
    a, b = defaultdict(list), defaultdict(list)
    for side, cords in ((a, row), (b, [c for r in others for c in r])):
        for c in cords:
            for what, x in c[trait].items():
                side[what].append(x)
    won = var = shift = pairs = 0
    for s in a:
        if s in b:
            won += sum((x > y)-(x < y) for x in a[s] for y in b[s])
            shift += sum(x-y for x in a[s] for y in b[s])
            pairs += len(a[s])*len(b[s])
            var += len(a[s])*len(b[s])*(len(a[s])+len(b[s])+1)/3
    return (abs(won)/var**.5, shift/pairs) if pairs >= 4 else None


def beside(rows, totals, entries):
    """{row: next six rows towards the entries}; rows of totals and single cords are never used for comparison."""
    step = 1 if sum(e > totals[0] for e in entries) >= len(entries)/2 else -1
    plain = [i for i, r in enumerate(rows) if len(r) >= 2 and i+1 not in totals]
    near = {i: [j for j in (plain if step > 0 else plain[::-1]) if (j-i)*step > 0][:NEAR] for i, r in enumerate(rows) if len(r) >= 2}
    return {i: js for i, js in near.items() if len(js) >= 2}


def like(rows, i, js, trait):
    """What on row i can be compared with the rows beside it."""
    there = {what for j in js for c in rows[j] for what in c[trait]}
    return [(n, what) for n, c in enumerate(rows[i]) for what in c[trait] if what in there]


def only(row, keep, trait, shift=0):
    return [{**c, trait: {what: x+shift for what, x in c[trait].items() if (n, what) in keep}} for n, c in enumerate(row)]


def usual(rows, totals, near, trait):
    """How many values can be compared on an ordinary row of this khipu (median)."""
    n = sorted(m for i, js in near.items() if i+1 not in totals and (m := len(like(rows, i, js, trait))))
    return n[len(n)//2] if n else 0


def measured(rows, totals, entries, trait):
    """[(z, mean difference, is a row of totals)]. A row of totals offering more values than an ordinary row is thinned to as many, averaged over 50 random choices:
    more values alone would give a larger z."""
    near, out = beside(rows, totals, entries), []
    cap = usual(rows, totals, near, trait)
    for i, js in near.items():
        others, can = [rows[j] for j in js], like(rows, i, js, trait)
        x = differ(rows[i], others, trait)
        if x and i+1 in totals and len(can) > cap:
            rng = random.Random(i)
            thin = [y for _ in range(50) if (y := differ(only(rows[i], set(rng.sample(can, cap)), trait), others, trait))]
            x = (sum(z for z, _ in thin)/len(thin), x[1]) if thin else None
        if x:
            out.append((*x, i+1 in totals))
    return out


def ranked(v):
    order = sorted(x for x, *_ in v)
    return [([(order.index(x)+(order.count(x)-1)/2)/len(v) for x, *_ in v], [t for *_, t in v])]


def collect(data, trait):
    out = {}
    for k, (totals, entries) in TOTALS.items():
        v = measured(data[k], totals, list(entries), trait)
        if len(v) >= 4 and 0 < sum(t for *_, t in v) < len(v) and len({x for x, *_ in v}) > 1:
            out[k] = v
    return out


def outline():
    data = load()
    for trait in (*COUNTED, LOOSE):
        got = collect(data, trait)
        print(f"{trait}: {len(got)} khipus, {sum(t for v in got.values() for *_, t in v)} rows of totals, {sum(not t for v in got.values() for *_, t in v)} other rows", sorted(got))
        for name, want in (("rows of totals", True), ("other rows", False)):
            n = [len(like(data[k], i, js, trait)) for k in got for i, js in beside(data[k], TOTALS[k][0], list(TOTALS[k][1])).items() if (i+1 in TOTALS[k][0]) == want]
            print(f"   values that can be compared on {name}: {sum(n)/len(n):.1f} on average")


def plant(a):
    """Ordinary rows drawn at random play the rows of totals: same khipus, as many rows, and no more that can be compared than on the real rows of totals. Their values are shifted."""
    data, trait, shift, seed = a
    rng, khipus = random.Random(seed), {}
    for k in collect(data, trait):
        totals, entries = TOTALS[k]
        near = beside(data[k], totals, list(entries))
        known = {i: len(like(data[k], i, js, trait)) for i, js in near.items()}
        cap = usual(data[k], totals, near, trait)
        real = [min(n, cap) for i, n in known.items() if i+1 in totals and n]
        free = [i for i, n in known.items() if i+1 not in totals and n]
        pick, rows = rng.sample(free, min(len(real), len(free)-1)), list(data[k])
        for i, n in zip(pick, real):
            keep = like(data[k], i, near[i], trait)
            rows[i] = only(rows[i], set(rng.sample(keep, min(n, len(keep)))), trait, shift)
        v = [(differ(rows[i], [rows[j] for j in js if j not in pick], trait), i in pick) for i, js in near.items() if i+1 not in totals]
        v = [(*x, t) for x, t in v if x]
        if 0 < sum(t for *_, t in v) < len(v) and len({x for x, *_ in v}) > 1:
            khipus[k] = ranked(v)
    return trait, shift, score(khipus, rng, 400)[1] < .025


def power():
    data, got = load(), defaultdict(list)
    with Pool(6) as pool:
        for trait, s, ok in pool.imap_unordered(plant, [(data, t, s, i) for t, far in zip(COUNTED, ((0, 2, 4, 6), (0, 5, 10, 15))) for s in far for i in range(100)], 4):
            got[trait, s].append(ok)
    for (trait, s), v in sorted(got.items()):
        print(f"{trait} on rows of totals moved by {s} cm: found in {sum(v)} of {len(v)}")


def test():
    data = load()
    for i, trait in enumerate((*COUNTED, LOOSE)):
        got = collect(data, trait)
        z, p, each = score({k: ranked(v) for k, v in got.items()}, random.Random(i), DRAWS)
        side = [sum(x for _, x, t in v if t)/sum(t for *_, t in v) for v in got.values()]
        ranks = [r for v in got.values() for q in ranked(v) for r, t in zip(*q) if t]
        print(f"{trait}{' (not counted)' if trait == LOOSE else ''}: {len(got)} khipus, average rank {sum(ranks)/len(ranks):.0%}, z {z:.2f}, p {p:.4f}; larger than beside on {sum(x > 0 for x in side)}, smaller on {sum(x < 0 for x in side)}")
        print("   ", ", ".join(f"{k} {each[k][1]:.3f} ({s:+.1f})" for k, s in sorted(zip(got, side), key=lambda x: each[x[0]][1])))
    for trait in ("tying", "knot direction"):                   # does most of the row differ from most cords in the rows beside it?
        most = lambda cords: max("RVSZ", key=[c[trait] for c in cords].count) if any(c[trait] for c in cords) else ""
        seen = [(k, i+1, i+1 in totals, most(data[k][i]), most([c for j in js for c in data[k][j]])) for k, (totals, entries) in TOTALS.items() for i, js in beside(data[k], totals, list(entries)).items()]
        for name, want in (("rows of totals", True), ("other rows", False)):
            v = [x for x in seen if x[2] == want and x[3] and x[4]]
            print(f"{trait}: {sum(x[3] != x[4] for x in v)} of {len(v)} {name} on {len({x[0] for x in v})} khipus differ from the rows beside them", [x[:2] for x in v if x[3] != x[4]] if want else "")


# >>> Added after the results, except first rows, which the rules announced
def leave(got, drop=()):
    k = {k: ranked(v) for k, v in got.items() if k not in drop}
    z, p, _ = score(k, random.Random(9), DRAWS)
    return f"{len(k)} khipus, z {z:.2f}, p {p:.4f}"


def after():
    from find import FAMILIES
    data, trait = load(), "cord length"
    got = collect(data, trait)
    print("cord length without AS156:", leave(got, ["AS156"]))
    print("   without AS156, UR1175 and AS026B:", leave(got, ["AS156", "UR1175", "AS026B"]))
    early = [k for k in got if min(TOTALS[k][0]) <= 2]
    print("   totals in rows 1 to 2:", leave({k: got[k] for k in early}), "; totals later:", leave({k: got[k] for k in got if k not in early}))
    known, mine, best = set(TOTALS) | set(RULE_FROM), {}, {}
    everyone = turned.load()[0]
    for k in sorted(everyone, key=lambda k: (-sum(map(len, everyone[k])), k)):
        kin = next((set(f) for f in FAMILIES if k in f), {k})
        if not kin & known:
            best.setdefault(min(kin), k)
    for k in best.values():
        big = [i+1 for i, g in enumerate(everyone[k]) if len(g) >= 2]
        if len(big) >= 5:
            mine[k] = big[:1], big[1:]
    real = dict(TOTALS)
    TOTALS.clear()
    TOTALS.update(mine)
    rest = load()
    for t in (*COUNTED, LOOSE):
        first = collect(rest, t)
        ranks = [r for v in first.values() for q in ranked(v) for r, x in zip(*q) if x]
        side = [x for v in first.values() for _, x, e in v if e]
        print(f"first rows on khipus without known totals, {t}: average rank {sum(ranks)/len(ranks):.0%}, {leave(first)}; larger than beside on {sum(x > 0 for x in side)}, smaller on {sum(x < 0 for x in side)}")
    TOTALS.clear()
    TOTALS.update(real)
    numbers = {k: [[c[2] for c in g] for g in everyone[k]] for k in real}
    for t in COUNTED:                                          # ordinary rows: does the larger of two like numbers have the longer cord, or the lower knot?
        up = down = 0
        each = []
        for k, (totals, entries) in real.items():
            u = d = 0
            for i, js in beside(data[k], totals, list(entries)).items():
                if i+1 in totals:
                    continue
                for a, x in zip(numbers[k][i], data[k][i]):
                    for b, y in ((b, y) for j in js for b, y in zip(numbers[k][j], data[k][j])):
                        if a is not None and b is not None and a != b:
                            for w in x[t].keys() & y[t].keys():
                                s = (x[t][w]-y[t][w])*(a-b)
                                u += s > 0
                                d += s < 0
            if u+d >= 20:
                each.append(u/(u+d))
        print(f"ordinary rows, larger number and larger {t}: {sum(each)/len(each):.0%} of pairs on average, above half on {sum(x > .5 for x in each)} of {len(each)} khipus")
    print("AS156, lengths by row:", "; ".join(f"{i+1}: "+" ".join(f"{x:.0f}" if (x := next(iter(c[trait].values()), 0)) else "-" for c in r) for i, r in enumerate(data["AS156"])))
    print("AS156, numbers by row:", "; ".join(f"{i+1}: "+" ".join("-" if x is None else str(int(x)) for x in r) for i, r in enumerate(numbers["AS156"])))
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
