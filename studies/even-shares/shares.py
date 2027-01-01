"""Which khipus share a total out as evenly as whole numbers allow? Run: python studies/even-shares/shares.py outline|known|power|test"""
import csv
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

KNOWN = ("AS066", "AS156", "UR1161")                            # UR1161 is AS161; the Aschers' cases set the rule, so they stay out
SHORTEST, SMALLEST = 3, 5                                       # at least three cords, each 5 or more


def windows(cords):
    """Longest runs of neighbours that differ by at most 1 and are not all equal; a broken or empty cord ends a run."""
    out, n = [], len(cords)
    last = -1
    for i in range(n):
        j, lo, hi = i, None, None
        while j < n and cords[j][1] is not None and cords[j][1] >= SMALLEST:
            a, b = min(cords[j][1], lo if lo is not None else cords[j][1]), max(cords[j][1], hi if hi is not None else cords[j][1])
            if b-a > 1:
                break
            lo, hi, j = a, b, j+1
        if j-i >= SHORTEST and j > last and hi > lo:
            out.append(cords[i:j])
        last = max(last, j)
    return out


def blocks(rows):
    """Two or more whole groups in a row that are one such run; single cords between them (totals, marks) are passed over."""
    rows = [r for r in rows if len(r) > 1]
    whole = [all(x is not None and x >= SMALLEST for _, x in r) for r in rows]
    spread = lambda rs: max(x for r in rs for _, x in r)-min(x for r in rs for _, x in r)
    out, last = [], 0
    for i in range(len(rows)):
        j = i
        while j < len(rows) and whole[j] and spread(rows[i:j+1]) <= 1:
            j += 1
        if j-i > 1 and j > last and spread(rows[i:j]) == 1:
            out.append([c for r in rows[i:j] for c in r])
        last = max(last, j)
    return out


def load():
    """{khipu: ({(n, smaller number, how many are one larger): cord names}, numbers recorded on the khipu)}"""
    values = defaultdict(set)
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["valor"] and r["terminacion"] != "B":
                values[r["kfg_id"] or r["kh_id"]].add(int(float(r["valor"])))
    out = {}
    for k, groups in turned.load()[0].items():
        rows = [[(c[0], c[2]) for c in g] for g in groups]
        columns = defaultdict(list)                             # same place, same colour, group after group
        for g in groups:
            for i, c in enumerate(g):
                columns[len(g), i, c[1]].append((c[0], c[2]))
        runs = {}
        for w in [w for line in rows+[c for key, c in columns.items() if key[0] > 1] for w in windows(line)]+blocks(rows):
            v = [int(x) for _, x in w]
            runs.setdefault((len(v), min(v), sum(x > min(v) for x in v)), [name for name, _ in w])
        if runs:
            out[k] = runs, values[k]
    return out


def corpus():
    """One khipu per family, the one with most runs; the known cases left out."""
    data, best = load(), {}
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    for k in sorted(data, key=lambda k: (-len(data[k][0]), k)):
        best.setdefault(family(k), k)
    return {k: data[k] for k in sorted(best.values()) if k not in KNOWN}


def lengths(data):
    pool = defaultdict(list)
    for runs, _ in data.values():
        for n, _, b in runs:
            pool[n].append(b)
    return {n: x if len(x) >= 10 else list(range(1, n)) for n, x in pool.items()}


def digits():
    """Last digit of the smaller number in pairs of neighbours that differ by 1 and belong to no run. Halving a full ten never gives such a pair."""
    out = Counter()
    for k, groups in turned.load()[0].items():
        if k in KNOWN:
            continue
        for g in groups:
            v = [None]+[c[2] if c[2] is not None and c[2] >= SMALLEST else None for c in g]+[None]
            for i in range(1, len(v)-2):
                x, y = v[i], v[i+1]
                if x is not None and y is not None and abs(x-y) == 1:
                    lo, hi = min(x, y), max(x, y)
                    if v[i-1] not in (lo, hi) and v[i+2] not in (lo, hi):
                        out[int(lo) % 10] += 1
    return out


def chances(data):
    """{test: [(khipu, run, does the sum hit, chance by luck)]}"""
    pool, d = lengths(data), digits()
    total = sum(d.values())
    ten = {n: sum(d[x]/total*sum((n*x+b) % 10 == 0 for b in bs)/len(bs) for x in range(10)) for n, bs in pool.items()}
    out = {"full ten": [], "recorded": []}
    for k, (runs, have) in data.items():
        for n, v, b in runs:
            s = n*v+b
            out["full ten"].append((k, (n, v, b), s % 10 == 0, ten[n]))
            near = [n*(v+x)+y in have for x in (-2, -1, 1, 2) for y in pool[n]]      # sums that neighbouring numbers would have given
            out["recorded"].append((k, (n, v, b), s in have, sum(near)/len(near)))
    return out


def tail(ps, seen):
    """Exact chance of `seen` or more hits, each run with its own chance."""
    d = [1.0]
    for p in ps:
        d = [(d[i] if i < len(d) else 0)*(1-p)+(d[i-1]*p if i else 0) for i in range(len(d)+1)]
    return sum(d[seen:])


def shifted(data, seen, draws=5000):
    """Second check for full tens: all runs of a khipu move by the same random 0-9, so runs of one khipu do not count as independent."""
    rng, per = random.Random(2), []
    for runs, _ in data.values():
        per.append([sum((n*(v+x)+b) % 10 == 0 for n, v, b in runs) for x in range(10)])
    return (1+sum(sum(rng.choice(q) for q in per) >= seen for _ in range(draws)))/(draws+1)


def outline():
    data = corpus()
    print(len(data), "khipus with", sum(len(r) for r, _ in data.values()), "different runs; cords in a run:", sorted(Counter(n for r, _ in data.values() for n, _, _ in r).items()))
    print("last digits of the smaller number in lone pairs:", sorted(digits().items()))
    for name, x in chances(data).items():
        print(f"{name}: expected by luck {sum(q[3] for q in x):.1f} of {len(x)}")


def known():
    data = load()
    for k in KNOWN:
        runs, have = data[k]
        print(k, [f"{n} cords: {n-b} x {v}, {b} x {v+1}, sum {n*v+b}{' full ten' if (n*v+b) % 10 == 0 else ''}{' recorded' if n*v+b in have else ''}" for n, v, b in runs])


def power():
    rng, data = random.Random(1), corpus()
    for name, x in chances(data).items():
        ps = [q[3] for q in x]
        for share in (0, .05, .1, .2):
            found = sum(tail(ps, sum(rng.random() < share or rng.random() < p for p in ps)) < .025 for _ in range(300))
            print(f"{name}: {share:.0%} of the runs are true shares: found in {found/300:.0%} of tries")


def test():
    data = corpus()
    for name, x in chances(data).items():
        hits = [q for q in x if q[2]]
        print(f"{name}: {len(hits)} of {len(x)} runs, expected {sum(q[3] for q in x):.1f}, p {tail([q[3] for q in x], len(hits)):.4f}; on {len({q[0] for q in hits})} khipus")
        if name == "full ten":
            print(f"  khipus moved as a whole: p {shifted(data, len(hits)):.4f}")
            print("  last digit of the sums:", sorted(Counter((n*v+b) % 10 for _, (n, v, b), *_ in x).items()))
        alone = {k: tail([q[3] for q in x if q[0] == k], sum(q[0] == k for q in hits)) for k in {q[0] for q in hits}}
        ranked = sorted(alone, key=alone.get)
        passed = max((i for i, k in enumerate(ranked, 1) if alone[k] <= .05*i/len(data)), default=0)
        print("  pass BH 5%:", ranked[:passed], "| strongest:", ", ".join(f"{k} {alone[k]:.4f}" for k in ranked[:6]))
        for k, (n, v, b), *_ in sorted(hits, key=lambda h: (-h[1][0], h[0])):
            names = data[k][0][n, v, b]
            print(f"    {k:9} {names[0]}-{names[-1]}: {n-b} x {v}, {b} x {v+1} = {n*v+b}{'  (both)' if (n*v+b) % 10 == 0 and n*v+b in data[k][1] else ''}")


# >>> Added after the results
def cords(k):
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        return [r for r in csv.DictReader(f) if (r["kfg_id"] or r["kh_id"]) == k]


def thirds():
    """Numbers of 30 or more that end in 33, 34, 66 or 67 (a third or two thirds of a hundred) against all other endings that are not full tens."""
    per = defaultdict(lambda: [Counter(), None])
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            v = int(float(r["valor"] or 0))
            if v >= 30 and v % 10 and r["terminacion"] != "B":
                per[r["kfg_id"] or r["kh_id"]][0][v % 100] += 1
    khipus = Counter(e for c, _ in per.values() for e in c)
    print("khipus with each ending:", {e: khipus[e] for e in (31, 32, 33, 34, 35, 36, 64, 65, 66, 67, 68, 69)})
    third = (33, 34, 66, 67)
    rows = []
    every = sum(sum(c.values()) for c, _ in per.values())
    rate = sum(c[e] for c, _ in per.values() for e in third)/every
    for k, (c, _) in per.items():
        n, h = sum(c.values()), sum(c[e] for e in third)
        rows.append((tail([rate]*n, h) if h else 1, k, h, n))
    rows.sort()
    print(f"share of thirds on all khipus {rate:.3f}; {len(rows)} khipus; most unusual:")
    for p, k, h, n in rows[:12]:
        print(f"  {k:9} {h} of {n}, p {p:.1e}, after {len(rows)} khipus {min(1, p*len(rows)):.3f}", dict(per[k][0].most_common(6)))


def ur190():
    """Every three neighbours on UR190 that differ by at most 1, broken cords included, smaller number 10 or more."""
    v = [(r["cuerda"], int(float(r["valor"] or 0)), r["terminacion"] == "B", r["grupo"]) for r in cords("UR190") if r["nivel"] == "0" and r["tipo"] == "p"]
    for a, b, c in zip(v, v[1:], v[2:]):
        x = [a[1], b[1], c[1]]
        if a[3] == c[3] and min(x) >= 10 and max(x)-min(x) == 1:
            print(f"  {a[0]:5} {x} sum {sum(x)}{'  broken cord among them' if a[2] or b[2] or c[2] else ''}")


def sections():
    """UR190: each long section opens with ten small cords (six in the first two), then 3, 2, 3 and 2 cords. Sums by place."""
    from math import comb
    v = {int(r["cuerda"][1:]): (int(float(r["valor"] or 0)), r["terminacion"] == "B") for r in cords("UR190") if r["nivel"] == "0" and r["tipo"] == "p"}
    starts = {26: 32, 128: 134, 160: 170, 194: 204, 229: 239, 265: 275, 301: 311, 337: 347, 365: 375}
    say = lambda x: " ".join(f"{a}{'~' if b else ''}" for a, b in x)
    whole = {"three": [], "two": []}
    for first, at in starts.items():
        parts = [[v[at+i] for i in range(a, b)] for a, b in ((0, 3), (3, 5), (5, 8), (8, 10))]
        print(f"  section p{first}:", " | ".join(f"{say(x)} = {sum(a for a, _ in x)}" for x in parts))
        for x in parts:
            if not any(b for _, b in x):
                whole["three" if len(x) == 3 else "two"].append(sum(a for a, _ in x))
    for name, x in whole.items():
        h = sum(q % 10 == 0 for q in x)
        print(f"  {name} cords, none broken: sums {x}, full tens {h} of {len(x)}")
    # every other placement of three neighbours in the last 36 cords of a section, small numbers left out
    tried = {}
    for o in range(-10, 24):
        x = [[v[at+o+i] for i in range(3)] for at in starts.values() if all(at+o+i in v for i in range(3))]
        x = [q for q in x if sum(a for a, _ in q) >= 30]
        if len(x) >= 5:
            tried[o] = f"{sum(sum(a for a, _ in q) % 10 == 0 for q in x)}/{len(x)}"
    print("  three neighbours at every place, sums of 30 or more that are full tens:", tried)
    # luck: the same places filled with numbers of the same place from other sections
    rng, sets = random.Random(3), [[[v[at+i] for i in range(a, b)] for at in starts.values()] for a, b in ((0, 3), (5, 8))]
    count = lambda rows: sum(sum(a for a, _ in x) % 10 == 0 for x in rows if not any(b for _, b in x))
    real, every = sum(count(q) for q in sets), sum(sum(a for a, _ in x) % 10 == 0 for q in sets for x in q)
    fake = []
    for _ in range(20000):
        t = 0
        for q in sets:
            cols = [rng.sample(c, len(c)) for c in zip(*q)]
            t += sum(sum(a for a, _ in x) % 10 == 0 for x in zip(*cols))
        fake.append(t)
    print(f"  sums of three that are full tens, broken cords as read: {every} of 18; numbers exchanged between sections in the same place: {sum(fake)/len(fake):.1f} on average, p {(1+sum(f >= every for f in fake))/20001:.5f}")


def hp037():
    for k in ("HP037", "HP039"):
        v = [(r["cuerda"], int(float(r["valor"] or 0)), r["terminacion"]) for r in cords(k)]
        print(k, " ".join(f"{n}:{x}{'~' if t == 'B' else ''}" for n, x, t in v))
        big = [x for _, x, t in v if x >= 100 and x % 10 and t != "B"]
        print("  numbers of 100 or more that are not full tens:", big, "| within 1 of a multiple of 400/3:", sum(abs(x-round(x/(400/3))*400/3) <= 1 for x in big))
        near = [] if k != "HP037" else [q for q in range(300, 1001) if q % 3 and sum(abs(x-round(x/(q/3))*q/3) <= 1 for x in big) >= sum(abs(x-round(x/(400/3))*400/3) <= 1 for x in big)]
        print("  other totals between 300 and 1000 whose thirds fit as many:", near)


def after():
    thirds()
    ur190()
    sections()
    hp037()
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "known": known, "power": power, "test": test, "after": after}[stage]()
