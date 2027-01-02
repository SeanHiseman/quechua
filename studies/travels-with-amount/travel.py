"""Which cord features go with an amount when it is knotted again? Rules: RULES.md. Run: python travel.py power|test"""
import csv, random, re, sys
from collections import Counter, defaultdict
from math import log2
import pairs as P

FEATURES = ("colour", "ply", "attachment", "knot direction", "side cords")
SEEN_BEFORE = {"UR064", "UR068", "UR009", "UR021", "KH0049", "UR122", "UR1175", "UR233", "MM008", "MM015", "MM016", "UR212", "UR1131"}
ROUNDS = 20000


def cords():
    """{khipu: [(features, place in group, length) of each main cord, in the order of pairs.load()]}"""
    rows = defaultdict(list)
    with (P.DATA/"maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            rows[r["kfg_id"] or r["kh_id"]].append(r)
    out = {}
    for k, rs in rows.items():
        parents = {r["padre"] for r in rs if r["nivel"] != "0"}
        place, cs = Counter(), []
        for r in sorted((r for r in rs if r["nivel"] == "0" and r["tipo"] == "p"), key=lambda r: int(r["orden"])):
            dirs = Counter(d for d in r["knot_dirs"].upper().split(";") if d in ("S", "Z"))
            top = dirs.most_common(2)
            f = (re.sub(r"\([^)]*\)|\s", "", r["color"]) or None,
                 r["torsion"] if r["torsion"] in ("S", "Z") else None,
                 r["union"].upper() if r["union"].upper() in ("R", "V") else None,
                 top[0][0] if top and (len(top) == 1 or top[0][1] > top[1][1]) else None,
                 r["cuerda"] in parents)
            cs.append((f, place[r["grupo"]], float(r["largo"] or 0)))
            place[r["grupo"]] += 1
        out[k] = cs
    return out


def runs(C):
    """repeated runs, without pairs that are one object recorded twice; with the family of each"""
    seqs = P.load()
    n = Counter(v for s in seqs.values() for v in s if v is not None)
    bits = {v: log2(sum(n.values())/c) for v, c in n.items()}
    found = P.keep(P.find(seqs, bits, 30))
    lengths = defaultdict(list)
    for _, a, b, pp in found:
        if a != b:
            lengths[a, b] += [abs(C[a][i][2]-C[b][j][2]) <= 1 for i, j in pp if C[a][i][2] and C[b][j][2]]
    same = {k for k, v in lengths.items() if v and sum(v) >= 0.8*len(v)}
    found = [(a, b, pp) for _, a, b, pp in found if (a, b) not in same]
    parent = {}

    def root(x):
        while parent.get(x, x) != x:
            x = parent[x]
        return x
    for a, b, _ in found:
        parent[root(a)] = root(b)
    return [(root(a), a, b, pp) for a, b, pp in found], sorted(same)


def tables(C, found, k, other=None):
    """per run, two controls. shift: matches for every circular shift of the second side.
    place: for each aligned cord, (matched, share of cords of the other khipu at the same place in their group, outside the run, that match)."""
    out = {"shift": [], "place": []}
    for r, (family, a, b, pp) in enumerate(found):
        x = [C[a][i][0][k] for i, _ in pp]
        y = other[r] if other else [C[b][j][0][k] for _, j in pp]
        shifts = []
        for s in range(len(pp)):
            z = y[s:]+y[:s]
            both = [(p, q) for p, q in zip(x, z) if p is not None and q is not None]
            shifts.append(sum(p == q for p, q in both)/len(both) if both else None)
        if shifts[0] is not None and None not in shifts and len(set(shifts)) > 1:
            out["shift"].append((family, len(pp), shifts))
        used = {j for _, j in pp} | ({i for i, _ in pp} if a == b else set())
        cells = []
        for (_, j), p, q in zip(pp, x, y):
            pool = [c[0][k] for t, c in enumerate(C[b]) if t not in used and c[1] == C[b][j][1] and c[0][k] is not None]
            if p is not None and q is not None and pool:
                pool.append(q)                                  # the matched cord is one of the candidates
                share = sum(v == p for v in pool)/len(pool)
                if 0 < share < 1:
                    cells.append((int(p == q), share))
        if cells:
            out["place"].append((family, len(cells), cells))
    return out


def excess(table, control, rng, n=ROUNDS):
    """mean over families of the share of matches above chance, and the share of chance draws reaching it"""
    fams = defaultdict(list)
    for family, size, data in table:
        fams[family].append((size, data))
    if not fams:
        return 0.0, 1.0, 0, 0
    obs, draws, up = 0.0, [0.0]*n, 0
    for runs_ in fams.values():
        total = sum(s for s, _ in runs_)
        if control == "shift":
            mine = sum(s*(v[0]-sum(v)/len(v)) for s, v in runs_)/total
            for s, v in runs_:
                mean = sum(v)/len(v)
                for i, x in enumerate(rng.choices(v, k=n)):
                    draws[i] += s*(x-mean)/total
        else:
            cells = [c for _, d in runs_ for c in d]
            mine = sum(m-p for m, p in cells)/len(cells)
            for _, p in cells:
                for i in range(n):
                    draws[i] += ((rng.random() < p)-p)/len(cells)
        obs += mine
        up += mine > 0
    return obs/len(fams), (1+sum(d >= obs-1e-12 for d in draws))/(n+1), len(fams), up


def judge(t, rng, n):
    """pass: both controls p <= 0.01, also without any one family, and p <= 0.05 on families not compared before"""
    res = {}
    for control, table in t.items():
        full = excess(table, control, rng, n)
        worst = max((excess([x for x in table if x[0] != f], control, rng, n)[1] for f in {x[0] for x in table}), default=1.0)
        fresh = excess([x for x in table if x[0] not in SEEN_FAMILIES], control, rng, n)
        res[control] = (full, worst, fresh, full[1] <= 0.01 and worst <= 0.05 and fresh[1] <= 0.05)
    return res


def planted(C, found, k, q, rng):
    """a made-up second side: the real one rotated by a random step, then each cord takes the first side's value with chance q"""
    out = []
    for _, a, b, pp in found:
        y = [C[b][j][0][k] for _, j in pp]
        s = rng.randrange(1, len(y))
        y = y[s:]+y[:s]
        out.append([C[a][i][0][k] if rng.random() < q else v for (i, _), v in zip(pp, y)])
    return out


C = cords()
FOUND, SAME = runs(C)
SEEN_FAMILIES = {f for f, a, b, _ in FOUND if a in SEEN_BEFORE or b in SEEN_BEFORE}

if __name__ == "__main__":
    rng = random.Random(20270102)
    fams = defaultdict(set)
    for f, a, b, pp in FOUND:
        fams[f] |= {a, b}
    print("runs", len(FOUND), "aligned cords", sum(len(x[3]) for x in FOUND), "families", len(fams), "compared before", len(SEEN_FAMILIES))
    print("left out as one object recorded twice:", SAME)
    for k, name in enumerate(FEATURES):
        if sys.argv[1] == "power":
            line = []
            for q in (0, .25, .5, .75):
                hit = Counter()
                for _ in range(100):
                    res = judge(tables(C, FOUND, k, planted(C, FOUND, k, q, rng)), rng, 400)
                    hit.update({c: res[c][3] for c in res})
                    hit["both"] += all(r[3] for r in res.values())
                line.append(f"q={q}: shift {hit['shift']}% place {hit['place']}% both {hit['both']}%")
            print(name, " | ".join(line), flush=True)
        else:
            res = judge(tables(C, FOUND, k), rng, ROUNDS)
            for c, ((e, p, nf, up), worst, fresh, ok) in res.items():
                print(f"{name:15} {c:6} excess {e:+.3f} p {p:.4f} families {up}/{nf} above chance, worst leave-one-out p {worst:.4f}, new families {fresh[0]:+.3f} p {fresh[1]:.4f} ({fresh[2]}) pass {ok}")
            print(f"{name:15} PASS" if all(r[3] for r in res.values()) else f"{name:15} not passed", flush=True)
