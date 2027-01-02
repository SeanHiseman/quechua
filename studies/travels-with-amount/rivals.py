"""Rival explanations for the side-cord result, as fixed in ADDENDUM.md. Uses the runs of check.py."""
import collections, itertools, math, random
from check import setup, families, test, units

kh, seqs, weight, every, runs = setup()
FAM = families(runs)

def control(pool_ok, swap=False, keep=lambda n, i: True, which=None):
    """Blocks for the side-cord match against cords of one khipu that satisfy pool_ok(candidate, matched, khipu)."""
    blocks = []
    for n, (k, k2, pairs, _) in enumerate(runs):
        if which is not None and n not in which:
            continue
        if swap:
            k, k2, pairs = k2, k, [(b, a) for a, b in pairs]
        inrun = {b for _, b in pairs} | ({a for a, _ in pairs} if k == k2 else set())
        for i, (a, b) in enumerate(pairs):
            if not keep(n, i):
                continue
            x, y = kh[k][a], kh[k2][b]
            pool = [c["side"] for j, c in enumerate(kh[k2]) if j not in inrun and c["v"] is not None
                    and pool_ok(c, y, k2)]
            blocks.append((FAM[n], [float(x["side"] == y["side"])] + [float(x["side"] == s) for s in pool], 1))
    return blocks

def show(name, blocks):
    d, p = test(blocks)
    f = family_excess(blocks)
    vary = sum(abs(v) > 1e-9 for v in f.values())
    print(f"  {name:52} excess {d:+.3f} p {p:.4f} families varying {vary}/{len(f)} cords {len(blocks)}")

def family_excess(blocks):
    t = collections.defaultdict(float); n = collections.Counter()
    for f, v, m in blocks:
        t[f] += v[0] - sum(v) / len(v); n[f] += m
    return {f: t[f] / n[f] for f in t}

similar = lambda c, y, k: (c["v"] == 0) if y["v"] == 0 else (y["v"] / 2 <= c["v"] <= y["v"] * 2 and c["v"] > 0)
place = lambda c, y, k: c["place"] == y["place"]
SIZE = {}
for k, s in kh.items():
    g = collections.Counter(c["grupo"] for c in s)
    for c in s:
        c["gsize"] = g[c["grupo"]]
        c["back"] = g[c["grupo"]] - 1 - c["place"]

print("1 size")
for swap in (False, True):
    way = "pool = first khipu" if swap else "pool = second khipu"
    show("similar amount, " + way, control(similar, swap))
    show("similar amount and same place, " + way, control(lambda c, y, k: similar(c, y, k) and place(c, y, k), swap))
print("2 place")
for swap in (False, True):
    way = "pool = first khipu" if swap else "pool = second khipu"
    show("same place, group of same size, " + way,
         control(lambda c, y, k: place(c, y, k) and c["gsize"] == y["gsize"], swap))
    show("same place from the end, " + way, control(lambda c, y, k: c["back"] == y["back"], swap))

print("3 copying")
cover = collections.defaultdict(lambda: (set(), set()))
for k, k2, pairs, _ in runs:
    cover[k, k2][0].update(a for a, _ in pairs); cover[k, k2][1].update(b for _, b in pairs)
def share(r):
    k, k2 = r[:2]
    short = 0 if len(kh[k]) <= len(kh[k2]) else 1
    return len(cover[k, k2][short]) / len(kh[(k, k2)[short]])
subsets = {"within one khipu": {n for n, r in enumerate(runs) if r[0] == r[1]},
           "between khipus": {n for n, r in enumerate(runs) if r[0] != r[1]},
           "whole copies (>=80% of shorter)": {n for n, r in enumerate(runs) if r[0] != r[1] and share(r) >= 0.8},
           "partial copies (<80%)": {n for n, r in enumerate(runs) if r[0] != r[1] and share(r) < 0.8}}
allshift = units(kh, runs, "side", "shift")
for name, which in subsets.items():
    sub = [runs[n] for n in sorted(which)]
    # families keep the names of the full set so that subsets are comparable
    shift = []
    for n in sorted(which):
        shift += [(FAM[n], v, m) for f, v, m in units(kh, [runs[n]], "side", "shift")]
    print(f" {name}: {len(sub)} runs")
    show("shift control", shift)
    show("place control", control(place, which=which))

print("4 sums")
def linked(n):
    k, k2, pairs, _ = runs[n]
    total = sum(seqs[k][a] for a, _ in pairs)
    for khipu, idx in ((k, [a for a, _ in pairs]), (k2, [b for _, b in pairs])):
        s = seqs[khipu]; m = len(idx); own = set(idx)
        if any(v == total for j, v in enumerate(s) if j not in own):
            return True
        vals = [s[j] for j in idx]
        starts = [i for i in range(len(s) - m + 1)
                  if not own & set(range(i, i + m)) and None not in s[i:i + m]]
        for i, j in itertools.combinations(starts, 2):
            if j >= i + m and all(s[i + t] + s[j + t] == vals[t] for t in range(m)):
                return True
    return False
free = {n for n in range(len(runs)) if not linked(n)}
print("  runs tied to an account structure:", len(runs) - len(free))
def is_sum(c):
    vals = [int(float(x["valor"])) for x in c["kids"] if x["valor"] != ""]
    return bool(vals) and c["v"] and sum(vals) == c["v"]
def nosum(n, i):
    k, k2, pairs, _ = runs[n]
    a, b = pairs[i]
    return not (is_sum(kh[k][a]) or is_sum(kh[k2][b]))
print("  cords equal to the sum of their side cords:",
      sum(not nosum(n, i) for n in range(len(runs)) for i in range(len(runs[n][2]))))
show("without account runs, place control", control(place, which=free))
shift = []
for n in sorted(free):
    shift += [(FAM[n], v, m) for f, v, m in units(kh, [runs[n]], "side", "shift")]
show("without account runs, shift control", shift)
show("without sum cords, place control", control(place, keep=nosum))
cut = [(k, k2, [pairs[i] for i in range(len(pairs)) if nosum(n, i)], s) for n, (k, k2, pairs, s) in enumerate(runs)]
shift = []
for n, r in enumerate(cut):
    if len(r[2]) > 1:
        shift += [(FAM[n], v, m) for f, v, m in units(kh, [r], "side", "shift")]
show("without sum cords, shift control", shift)

print("5 dependence")
size = collections.Counter()
for f, r in zip(FAM, runs):
    size[f] += len(r[2])
for name, blocks in (("shift", allshift), ("place", control(place))):
    ex = family_excess(blocks)
    pos = sum(v > 1e-9 for v in ex.values()); neg = sum(v < -1e-9 for v in ex.values())
    sign = sum(math.comb(pos + neg, x) for x in range(pos, pos + neg + 1)) / 2 ** (pos + neg)
    vals = list(ex.values()); obs = sum(vals)
    nz = [v for v in vals if abs(v) > 1e-9]  # families with no excess do not change a flipped sum
    flips = sum(sum(s * v for s, v in zip(signs, nz)) >= obs - 1e-9
                for signs in itertools.product((1, -1), repeat=len(nz))) / 2 ** len(nz) if len(nz) <= 18 else None
    if flips is None:
        rng = random.Random(3)
        flips = sum(sum(v if rng.random() < 0.5 else -v for v in nz) >= obs - 1e-9 for _ in range(100000)) / 100000
    one = max(test([b for b in blocks if b[0] != f], 4000)[1] for f in ex)
    two = max(test([b for b in blocks if b[0] not in pair], 1000)[1] for pair in itertools.combinations(ex, 2))
    print(f"  {name}: families +{pos} -{neg} zero {len(ex)-pos-neg}; sign test p {sign:.4f}; sign flip p {flips:.4f};"
          f" worst leave-one-out p {one:.4f}; worst leave-two-out p {two:.4f}")
    for f, v in sorted(ex.items(), key=lambda x: -x[1]):
        print(f"      {f:8} {v:+.3f} cords {size[f]}")

print("6 recording")
copied = set()
for n, (k, k2, pairs, _) in enumerate(runs):
    d = [kh[k][a]["knot_positions_cm"] == kh[k2][b]["knot_positions_cm"] for a, b in pairs
         if kh[k][a]["knot_positions_cm"] and kh[k2][b]["knot_positions_cm"]]
    if len(d) >= 3 and sum(d) / len(d) >= 0.8:
        copied.add(n)
print("  runs with identical knot positions:", len(copied))
series = lambda k: "".join(ch for ch in k if ch.isalpha())
for name, which in (("without those", set(range(len(runs))) - copied),
                    ("different recording series", {n for n, r in enumerate(runs) if series(r[0]) != series(r[1])})):
    shift = []
    for n in sorted(which):
        shift += [(FAM[n], v, m) for f, v, m in units(kh, [runs[n]], "side", "shift")]
    print(f" {name}: {len(which)} runs")
    show("shift control", shift)
    show("place control", control(place, which=which))

print("numbers on side cords where both entries have them")
both = same = one = 0
for k, k2, pairs, _ in runs:
    for a, b in pairs:
        x, y = kh[k][a], kh[k2][b]
        if x["side"] and y["side"]:
            both += 1
            same += sorted(c["valor"] for c in x["kids"]) == sorted(c["valor"] for c in y["kids"])
        elif x["side"] or y["side"]:
            one += 1
print("  both", both, "same numbers", same, "only one", one)
