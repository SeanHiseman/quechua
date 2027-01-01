"""Do some places hold round numbers and others exact ones? Run: python studies/round-places/places.py outline|power|test"""
import csv
import random
import sys
from bisect import bisect
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

TESTS = ("form", "position", "colour")
SIZES = (20, 50, 100, 200, 500, 1000)                           # numbers are compared only within 10-19, 20-49, 50-99 ...
RULE_FROM = "MM001"                                             # set the question, so stays out
ROUNDS, MATCH = 4, .7


def load():
    """{test: {khipu: [(stratum, place, is a full ten, is first, is last)]}}, whole cords of 10 or more, each number once in a place."""
    whole = set()
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["terminacion"] == "K":
                whole.add((r["kfg_id"] or r["kh_id"], r["cuerda"]))
    out = {t: {} for t in TESTS}
    for k, groups in turned.load()[0].items():
        good = lambda c: (k, c[0]) in whole and c[2] is not None and c[2] >= 10
        rows = {t: {} for t in TESTS}
        sizes = defaultdict(list)
        for i, g in enumerate(groups):
            if len(g) >= 3:
                sizes[len(g)].append(g)
            for c in g:
                if good(c):
                    rows["colour"].setdefault((c[1], c[2]), ((i, bisect(SIZES, c[2])), c[1], c[2] % 10 == 0, False, False))
        for n, gs in sizes.items():
            usual = [Counter(g[i][1] for g in gs).most_common(1)[0][0] for i in range(n)]
            alike = [g for g in gs if sum(g[i][1] == usual[i] for i in range(n)) >= MATCH*n]
            for t, use in (("form", alike if len(set(usual)) > 1 else []), ("position", gs)):
                for g in use if len(use) >= ROUNDS else []:
                    for i, c in enumerate(g):
                        if good(c):
                            rows[t].setdefault((n, i, c[2]), ((n, bisect(SIZES, c[2])), (n, i), c[2] % 10 == 0, i == 0, i == n-1))
        for t in TESTS:
            strata = defaultdict(list)
            for x in rows[t].values():
                strata[x[0]].append(x)
            use = [x for s in strata.values() if len({y[1] for y in s}) > 1 and len({y[2] for y in s}) > 1 for x in s]    # others say nothing
            if sum(x[2] for x in use) >= 5 and sum(not x[2] for x in use) >= 5:
                out[t][k] = use
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    for t in TESTS:                                             # one khipu per family, the one with most numbers
        best = {}
        for k in sorted(out[t], key=lambda k: (-len(out[t][k]), k)):
            best.setdefault(family(k), k)
        out[t] = {k: out[t][k] for k in sorted(best.values()) if k != RULE_FROM}
    return out


def shuffle(a):
    """Real and shuffled scores: unevenness between places, and round numbers on the first and last place beyond their share."""
    rows, draws, seed = a
    rng, strata = random.Random(seed), defaultdict(list)
    for s, place, tens, first, last in rows:
        strata[s].append((place, tens, first, last))
    count, due, f0, l0 = Counter(x[1] for x in rows), Counter(), 0, 0
    for s in strata.values():
        share = sum(x[1] for x in s)/len(s)
        for x in s:
            due[x[0]] += share
            f0 += share*x[2]
            l0 += share*x[3]
    def score(hit):
        got = Counter(x[0] for x in hit)
        return sum((got[p]-due[p])**2/count[p] for p in count), sum(x[2] for x in hit)-f0, sum(x[3] for x in hit)-l0
    real = score([x for s in strata.values() for x in s if x[1]])
    fake = [score([x for s in strata.values() for x in rng.sample(s, sum(y[1] for y in s))]) for _ in range(draws)]
    return real, fake


def together(results, i):
    """All khipus as one: p for the summed score, each khipu put on its own scale."""
    real, fake = 0, [0]*len(results[0][1])
    for r, f in results:
        v = [x[i] for x in f]
        m = sum(v)/len(v)
        sd = (sum((x-m)**2 for x in v)/len(v))**.5
        if sd > 1e-9:
            real += (r[i]-m)/sd
            fake = [a+(x-m)/sd for a, x in zip(fake, v)]
    return real/len(results)**.5, (1+sum(x >= real-1e-9 for x in fake))/(1+len(fake)), (1+sum(x <= real+1e-9 for x in fake))/(1+len(fake))


def outline():
    for t, ks in load().items():
        n = [len(v) for v in ks.values()]
        print(f"{t:9} {len(ks)} khipus, {sum(n)} numbers, median {sorted(n)[len(n)//2]} each; full tens {sum(x[2] for v in ks.values() for x in v)}")


def plant(a):
    """A third of the places hold 85% full tens, the rest 30%, on a share of the khipus; the others are shuffled."""
    ks, share, seed = a
    rng, results, each = random.Random(seed), [], []
    for k, rows in ks.items():
        places = sorted({x[1] for x in rows}, key=str)
        marked = rng.random() < share
        if marked:
            chosen = set(rng.sample(places, max(1, round(len(places)/3))))
            rows = [(s, p, rng.random() < (.85 if p in chosen else .3), f, l) for s, p, _, f, l in rows]
        else:
            strata = defaultdict(list)
            for x in rows:
                strata[x[0]].append(x)
            rows = [x[:2]+(t,)+x[3:] for s in strata.values() for x, t in zip(s, rng.sample([y[2] for y in s], len(s)))]
        r = shuffle((rows, 200, seed))
        results.append(r)
        if marked:
            each.append(sum(f[0] >= r[0][0]-1e-9 for f in r[1]) < 10)
    return share, together(results, 0)[1] < .05, sum(each), len(each)


def power():
    data = load()
    with Pool(6) as pool:
        for t in TESTS:
            got = defaultdict(list)
            for s, *x in pool.imap_unordered(plant, [(data[t], s, i) for s in (0, .1, .25, .5) for i in range(60)]):
                got[s].append(x)
            for s, x in sorted(got.items()):
                n = sum(q[2] for q in x)
                print(f"{t:9} planted on {s:.0%} of khipus: found by all together in {sum(q[0] for q in x)} of {len(x)} tries" + (f"; a planted khipu alone at p < 0.05 in {sum(q[1] for q in x)/n:.0%}" if n else ""))


def test():
    data = load()
    with Pool(6) as pool:
        for t in TESTS:
            ks = list(data[t])
            r = pool.map(shuffle, [(data[t][k], 4000, 1) for k in ks], 2)
            alone = {k: (1+sum(f[0] >= x[0][0]-1e-9 for f in x[1]))/4001 for k, x in zip(ks, r)}
            ranked = sorted(ks, key=alone.get)
            passed = max((i for i, k in enumerate(ranked, 1) if alone[k] <= .05*i/len(ranked)), default=0)
            z, p, _ = together(r, 0)
            print(f"{t:9} {len(ks)} khipus together: z {z:.2f}, p {p:.4f}; alone p < 0.05 on {sum(v < .05 for v in alone.values())}, expected {.05*len(ks):.1f}; pass BH 5%: {ranked[:passed]}")
            print("          strongest:", ", ".join(f"{k} {alone[k]:.4f}" for k in ranked[:8]))
            if t != "colour":
                for name, i in (("first", 1), ("last", 2)):
                    z, more, less = together(r, i)
                    print(f"          {name} cord: z {z:.2f}, p for fewer full tens {less:.4f}, for more {more:.4f}")


# >>> Added after the results
def whole_cords():
    ends = {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            ends[r["kfg_id"] or r["kh_id"], r["cuerda"]] = r["terminacion"] == "K"
    return ends


def mm001():
    """The khipu that set the question, under the same rules, with the places of its own study."""
    sys.path.insert(0, str(HERE.parent / "mm001-form"))
    import form
    ends = whole_cords()
    for name, accounts in (("three large accounts", ("A2", "X", "B")), ("accounts 2 and 3 only", ("A2", "X"))):
        rows = {}
        for a in accounts:
            for s in form.ACCOUNTS[a]:
                for i, p in enumerate(form.cells(s)):
                    if p and ends["MM001", f"p{p}"] and form.MAIN[p][0] >= 10:
                        place = "head" if i == 0 else "green or yellow" if i in (2, 3) else "last four"
                        rows.setdefault((a, i, form.MAIN[p][0]), (bisect(SIZES, form.MAIN[p][0]), place, form.MAIN[p][0] % 10 == 0, i == 0, False))
        real, fake = shuffle((list(rows.values()), 4000, 1))
        print(f"MM001, {name}: {len(rows)} numbers, places uneven p {(1+sum(f[0] >= real[0]-1e-9 for f in fake))/4001:.4f}; first cord fewer full tens p {(1+sum(f[1] <= real[1]+1e-9 for f in fake))/4001:.4f}")
        print("   ", {q: f"{sum(x[2] for x in rows.values() if x[1] == q)} of {sum(x[1] == q for x in rows.values())}" for q in ("head", "green or yellow", "last four")})


def sections():
    """Do round numbers gather in some groups instead? A place is now a whole group, a half of the khipu, or a pair of neighbours in a group."""
    ends, data = whole_cords(), {"group": {}, "half": {}, "neighbour": {}}
    for k, groups in turned.load()[0].items():
        rows = {t: {} for t in data}
        for i, g in enumerate(groups):
            for j, c in enumerate(g):
                if ends[k, c[0]] and c[2] is not None and c[2] >= 10:
                    b, tens = bisect(SIZES, c[2]), c[2] % 10 == 0
                    rows["group"].setdefault((i, c[2]), (b, i, tens, False, False))
                    rows["half"].setdefault((i, c[2]), (b, i < len(groups)/2, tens, False, False))
                    rows["neighbour"].setdefault((i, c[2]), ((i, b), j//2, tens, False, False))
        for t in data:
            strata = defaultdict(list)
            for x in rows[t].values():
                strata[x[0]].append(x)
            use = [x for s in strata.values() if len({y[1] for y in s}) > 1 and len({y[2] for y in s}) > 1 for x in s]
            if sum(x[2] for x in use) >= 5 and sum(not x[2] for x in use) >= 5:
                data[t][k] = use
    family = lambda k: min(next((f for f in FAMILIES if k in f), {k}))
    with Pool(6) as pool:
        for t, ks in data.items():
            best = {}
            for k in sorted(ks, key=lambda k: (-len(ks[k]), k)):
                best.setdefault(family(k), k)
            names = sorted(k for k in best.values() if k != RULE_FROM)
            r = pool.map(shuffle, [(ks[k], 2000, 1) for k in names], 2)
            alone = {k: (1+sum(f[0] >= x[0][0]-1e-9 for f in x[1]))/2001 for k, x in zip(names, r)}
            ranked = sorted(names, key=alone.get)
            passed = max((i for i, k in enumerate(ranked, 1) if alone[k] <= .05*i/len(ranked)), default=0)
            z, p, _ = together(r, 0)
            print(f"{t:9} {len(names)} khipus, {sum(len(ks[k]) for k in names)} numbers: z {z:.2f}, p {p:.4f}; alone p < 0.05 on {sum(v < .05 for v in alone.values())}, expected {.05*len(names):.1f}; pass BH 5%: {[(k, round(alone[k], 4)) for k in ranked[:passed]]}")
            of = dict(zip(names, r))
            print("          strongest:", ", ".join(f"{k} {alone[k]:.4f}" for k in ranked[:5]), "| p without the strongest one, three:", [round(together([of[k] for k in ranked[n:]], 0)[1], 4) for n in (1, 3)])


def as156():
    """The Aschers' sums for AS156: four pairs at the start add up the seven pairs of each colour before and after the marker."""
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        v = {int(r["cuerda"][1:]): (int(float(r["valor"] or 0)), r["terminacion"]) for r in csv.DictReader(f) if r["kfg_id"] == "AS156" and r["cuerda"][0] == "p"}
    for name, total, start in (("before, mottled and white", 1, 9), ("before, brown", 3, 11), ("after, mottled and white", 5, 38), ("after, brown", 7, 40)):
        for j in (0, 1):
            x = [v[p+j] for p in range(start, start+27, 4)]
            print(f"AS156 {name}, cord {j+1}: total {v[total+j][0]}, seven cords {[a if e != 'B' else 'broken' for a, e in x]}, sum {sum(a for a, _ in x)}")


def after():
    mm001()
    as156()
    sections()
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
