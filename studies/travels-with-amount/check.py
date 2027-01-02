"""Second program, written from README.md and RULES.md only (pairs.py and travel.py not opened).

Choices the rules did not fix (mine): input is maestro_cuerdas.csv; a run is a contiguous block of
pendant cords, read forwards or backwards; its score is the sum of -log2(corpus share of each amount);
overlapping runs of one khipu pair are resolved by score."""
import csv, math, random, collections, itertools, re, sys
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "maestro_cuerdas.csv"
# "python check.py script" adopts the choices that only pairs.py/travel.py stated (read after my first run):
# broken cords (terminacion B or R) have no amount; zeros and immediate repeats add nothing to a run's score;
# colour codes are compared without bracketed positions; khipus are named by kfg_id (the UR numbers).
SCRIPT = "script" in sys.argv[1:]
FEATURES = ["side", "colour", "knot", "attach", "ply"]
BEFORE = [{"UR064", "UR068"}, {"UR009", "UR021"}, {"KH0049", "UR122"}, {"UR1175", "UR233"}]

def load():
    rows = list(csv.DictReader(open(DATA, encoding="utf-8")))
    if SCRIPT:
        for r in rows:
            r["kh_id"] = r["kfg_id"] or r["kh_id"]
            r["color"] = re.sub(r"\([^)]*\)|\s", "", r["color"])
    kids = collections.defaultdict(list)
    for r in rows:
        if r["padre"]:
            kids[r["kh_id"], r["padre"]].append(r)
    khipus = collections.defaultdict(list)
    for r in sorted(rows, key=lambda r: (r["kh_id"], int(r["orden"]))):
        if r["tipo"] == "p" and r["nivel"] == "0":
            khipus[r["kh_id"]].append(r)
    for k, cords in khipus.items():
        place = collections.Counter()
        for r in cords:
            r["place"] = place[r["grupo"]]
            place[r["grupo"]] += 1
            r["v"] = int(float(r["valor"])) if r["valor"] != "" else None
            if SCRIPT and r["terminacion"] in ("B", "R"):
                r["v"] = None
            r["kids"] = kids[k, r["cuerda"]]
            d = [x for x in r["knot_dirs"].upper().split(";") if x in ("S", "Z")]
            top = collections.Counter(d).most_common(2)
            r["side"] = bool(r["kids"])
            r["colour"] = r["color"] or None
            r["knot"] = top[0][0] if top and (len(top) == 1 or top[0][1] > top[1][1]) else None
            r["attach"] = r["union"].upper() if r["union"].upper() in ("R", "V") else None
            r["ply"] = r["torsion"] if r["torsion"] in ("S", "Z") else None
    return dict(khipus)

def find_runs(seqs, weight, threshold=30.0):
    """All maximal equal blocks (>=5 cords, >=4 distinct, score>=threshold) between and within khipus."""
    index = collections.defaultdict(list)
    for k, s in seqs.items():
        for i in range(len(s) - 4):
            g = tuple(s[i:i + 5])
            if None not in g:
                index[g].append((k, i))
    found = {}
    for k, s in seqs.items():
        for step in (1, -1):
            t = s if step == 1 else s[::-1]
            for i in range(len(t) - 4):
                for k2, j in index.get(tuple(t[i:i + 5]), ()):
                    if k2 < k:
                        continue
                    a0 = i if step == 1 else len(s) - 1 - i
                    s2 = seqs[k2]
                    # walk both ways along the alignment a -> b
                    def ok(a, b):
                        return 0 <= a < len(s) and 0 <= b < len(s2) and s[a] is not None and s[a] == s2[b]
                    if ok(a0 - step, j - 1):
                        continue  # not the start of a maximal block
                    a, b = a0, j
                    pairs = []
                    while ok(a, b):
                        pairs.append((a, b))
                        a, b = a + step, b + 1
                    if k == k2 and {p[0] for p in pairs} & {p[1] for p in pairs}:
                        continue
                    if k == k2 and min(p[0] for p in pairs) > min(p[1] for p in pairs):
                        continue
                    vals = [s[p[0]] for p in pairs]
                    score = sum(weight[v] for m, v in enumerate(vals)
                                if not SCRIPT or (v and (not m or v != vals[m - 1])))
                    if len(pairs) >= 5 and len(set(vals)) >= 4 and score >= threshold:
                        found[k, k2, tuple(pairs)] = score
    used = collections.defaultdict(set)
    out = []
    for (k, k2, pairs), score in sorted(found.items(), key=lambda x: (-x[1], x[0])):
        a = {p[0] for p in pairs}; b = {p[1] for p in pairs}
        if a & used[k, k2, 0] or b & used[k, k2, 1] or (k == k2 and (a & used[k, k2, 1] or b & used[k, k2, 0])):
            continue
        used[k, k2, 0] |= a; used[k, k2, 1] |= b
        out.append((k, k2, list(pairs), score))
    return out

def same_object(kh, run):
    k, k2, pairs, _ = run
    d = []
    for a, b in pairs:
        x, y = kh[k][a]["largo"], kh[k2][b]["largo"]
        if x and y and float(x) > 0 and float(y) > 0:
            d.append(abs(float(x) - float(y)) <= 1.0)
    return len(d) >= 3 and sum(d) / len(d) >= 0.8

def families(runs):
    up = {}
    def root(x):
        up.setdefault(x, x)
        while up[x] != x:
            up[x] = up[up[x]]; x = up[x]
        return x
    for k, k2, *_ in runs:
        up[root(k)] = root(k2)
    return [root(r[0]) for r in runs]

def setup():
    kh = load()
    counts = collections.Counter(c["v"] for s in kh.values() for c in s if c["v"] is not None)
    n = sum(counts.values())
    weight = {v: -math.log2(c / n) for v, c in counts.items()}
    seqs = {k: [c["v"] for c in s] for k, s in kh.items()}
    every = find_runs(seqs, weight)
    runs = [r for r in every if not same_object(kh, r)]
    return kh, seqs, weight, every, runs

def units(kh, runs, feature, control, second=None):
    """Per run: a list of alternative assignments. Returns blocks of (family, options); each option is
    the summed match of one random alternative, options[0] is what was observed."""
    fam = families(runs)
    blocks = []
    for n, (k, k2, pairs, _) in enumerate(runs):
        first = [kh[k][a][feature] for a, b in pairs]
        other = second[n] if second else [kh[k2][b][feature] for a, b in pairs]
        if control == "shift":
            m = len(pairs)
            opts = []
            for s in range(m):
                mm = [None if first[i] is None or other[(i + s) % m] is None
                      else float(first[i] == other[(i + s) % m]) for i in range(m)]
                opts.append(mm)
            # keep cords known at rotation 0; unknown partner after rotation counts at the run's mean
            keep = [i for i in range(m) if opts[0][i] is not None]
            vals = []
            for o in opts:
                known = [o[i] for i in keep if o[i] is not None]
                fill = sum(known) / len(known) if known else 0.0
                vals.append(sum(fill if o[i] is None else o[i] for i in keep))
            if keep:
                blocks.append((fam[n], vals, len(keep)))
        else:
            inrun = {b for _, b in pairs} | ({a for a, _ in pairs} if k == k2 else set())
            for i, (a, b) in enumerate(pairs):
                if first[i] is None or other[i] is None:
                    continue
                pool = [c[feature] for j, c in enumerate(kh[k2]) if j not in inrun
                        and c["place"] == kh[k2][b]["place"] and c[feature] is not None]
                vals = [float(first[i] == other[i])] + [float(first[i] == x) for x in pool]
                blocks.append((fam[n], vals, 1))
    return blocks

def test(blocks, draws=20000, seed=1, informative=False):
    """Family-weighted (match - expectation); one-sided Monte Carlo p.
    informative=True (travel.py's choice) averages only over cords whose alternatives differ."""
    if informative:
        blocks = [b for b in blocks if max(b[1]) - min(b[1]) > 1e-12]
    if not blocks:
        return float("nan"), 1.0
    size = collections.Counter()
    for f, v, m in blocks:
        size[f] += m
    nf = len(size)
    parts = []
    obs = 0.0
    for f, v, m in blocks:
        mean = sum(v) / len(v)
        x = [(y - mean) / size[f] / nf for y in v]
        obs += x[0]
        if max(x) - min(x) > 1e-12:
            parts.append(x)
    rng = random.Random(seed)
    hit = 0
    for _ in range(draws):
        t = 0.0
        for x in parts:
            t += x[int(rng.random() * len(x))]
        hit += t >= obs - 1e-9
    return obs, (hit + 1) / (draws + 1)

def subsets(blocks, runs):
    fam = families(runs)
    loo = []
    for f in set(fam):
        loo.append((test([b for b in blocks if b[0] != f], 4000), f))
    old = {f for f, r in zip(fam, runs) if any(r[0] in s or r[1] in s for s in BEFORE)
           or any(x.startswith("MM") or x == "UR212" for x in r[:2])}
    return loo, [b for b in blocks if b[0] not in old], len(set(fam) - old)

def main():
    kh, seqs, weight, every, runs = setup()
    rng = random.Random(7)
    sh = []
    for _ in range(0 if SCRIPT else 20):
        s2 = {k: rng.sample(s, len(s)) for k, s in seqs.items()}
        sh.append(len(find_runs(s2, weight)))
    print("runs", len(every), "after same-object rule", len(runs), "cords", sum(len(r[2]) for r in runs),
          "families", len(set(families(runs))), "shuffled mean", sum(sh) / len(sh) if sh else "(not run)")
    fam = families(runs)
    for r, f in sorted(zip(runs, fam), key=lambda x: (x[1], x[0][0])):
        k, k2, p, sc = r
        print(f"  {f:8} {k:8} {p[0][0]+1:>3}-{p[-1][0]+1:<3} {k2:8} {p[0][1]+1:>3}-{p[-1][1]+1:<3} n={len(p)} score={sc:.0f}")
    print("dropped as same object:", [(r[0], r[1], len(r[2])) for r in every if r not in runs])
    for feat in FEATURES:
        for ctl in ("shift", "place"):
            bl = units(kh, runs, feat, ctl)
            d, p = test(bl)
            di, pi = test(bl, informative=True)
            loo, new, nn = subsets(bl, runs)
            dn, pn = test(new)
            print(f"{feat:7} {ctl:5} excess {d:+.3f} p {p:.4f} | worst leave-one-out p {max(x[0][1] for x in loo):.4f}"
                  f" | new families ({nn}) {dn:+.3f} p {pn:.4f} | informative cords only {di:+.3f} p {pi:.4f}")

def power(trials=200):
    kh, seqs, weight, every, runs = setup()
    rng = random.Random(11)
    fam = families(runs)
    for feat in ["side"]:
        passed = 0
        for t in range(trials):
            fake = []
            for k, k2, pairs, _ in runs:
                first = [kh[k][a][feat] for a, _ in pairs]
                other = [kh[k2][b][feat] for _, b in pairs]
                s = rng.randrange(1, len(other))
                other = other[s:] + other[:s]
                fake.append([first[i] if rng.random() < 0.5 and first[i] is not None else other[i]
                             for i in range(len(other))])
            ok = True
            for ctl in ("shift", "place"):
                bl = units(kh, runs, feat, ctl, fake)
                if test(bl, 500, t, informative=SCRIPT)[1] > 0.01:
                    ok = False; break
                if any(test([b for b in bl if b[0] != f], 200, t, informative=SCRIPT)[1] > 0.05 for f in set(fam)):
                    ok = False; break
                if test(subsets_new(bl, runs), 400, t, informative=SCRIPT)[1] > 0.05:
                    ok = False; break
            passed += ok
        print("power q=0.5", feat, passed / trials, flush=True)

def subsets_new(blocks, runs):
    fam = families(runs)
    old = {f for f, r in zip(fam, runs) if any(r[0] in s or r[1] in s for s in BEFORE)
           or any(x.startswith("MM") or x == "UR212" for x in r[:2])}
    return [b for b in blocks if b[0] not in old]

if __name__ == "__main__":
    power() if "power" in sys.argv[1:] else main()
