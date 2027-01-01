"""Which pieces were recorded back to front? Run: python studies/turned-pieces/turned.py outline|power|test|scan ..."""
import csv
import sqlite3
import sys
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import groupby
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data"
NOTED = {"UR123": [["p52"]], "UR263": ["fragment 1"], "UR113": [["p1", "p6", "p20"]], "UR114": [["p2", "p10"]],
         "AS206": [["p26"]], "AS072": [["p24"]]}                # pieces that a catalogue note calls loose, mended or turned
SEEN = ("UR118", "p2")                                          # the case that started this
FAMILIES = ["AS026", "AS035", "AS207", "AS35", "HP046", "HP051", "UR053", "UR056", "UR058", "UR1033", "UR1162", "UR116", "UR117",
            "UR131", "UR267", "UR273", "UR274"]


def load():
    """{khipu: [group]}; a group is a list of (name, colour, number or None, has side cord, tying)."""
    rows, sided = defaultdict(list), set()
    with (DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k = r["kfg_id"] or r["kh_id"]
            if r["nivel"] == "0" and r["tipo"] == "p":
                rows[k].append(r)
            elif r["nivel"] != "0":
                sided.add((k, r["padre"]))
    db = sqlite3.connect(f"file:{(DATA / 'khipu.db').as_posix()}?mode=ro", uri=True)
    # >>> Added later: markers and top cords are not among the cords here; with them left in, 12 faulty khipus were missed
    db.execute("create temp view cord as select * from main.cord where coalesce(CORD_CLASSIFICATION, '') not in ('M', 'T')")
    # <<<
    order = defaultdict(list)
    for name, *rest in db.execute("select m.INVESTIGATOR_NUM, k.ORDINAL, c.CLUSTER_ORDINAL, c.CORD_LENGTH, c.ATTACHMENT_TYPE from cord c "
                                  "join khipu_main m using(KHIPU_ID) join cord_cluster k on k.CLUSTER_ID=c.CLUSTER_ID where c.CORD_LEVEL=1 order by c.CORD_ORDINAL"):
        order[name.replace(" ", "_")].append(rest)
    size = lambda x: round(float(x or 0), 1)
    khipus, repaired = {}, []
    for k, rs in rows.items():
        key = [r["grupo"] for r in rs]
        d = order.get(k, [])
        if len(d) == len(rs):
            fits = lambda rr, dd: sum(size(r["largo"]) == size(x[2]) and r["union"][:1] == (x[3] or "")[:1] for r, x in zip(rr, dd)) / len(rr)
            by_place = sorted(d, key=lambda x: (x[1], x[0]))    # the faulty tables run through first cords, then second cords, and so on
            if fits(rs, d) < .5 and fits(rs, by_place) > .95:
                pairs = sorted(zip(by_place, rs), key=lambda x: (x[0][0], x[0][1]))
                rs, key = [r for _, r in pairs], [x[0] for x, _ in pairs]
                repaired.append(k)
        cords = [(r["cuerda"], r["color"], None if r["terminacion"] == "B" or r["valor"] == "" else float(r["valor"]), (k, r["cuerda"]) in sided,
                  r["union"].upper()[:1]) for r in rs]
        khipus[k] = [[c for _, c in g] for _, g in groupby(zip(key, cords), key=lambda x: x[0])]
    return khipus, repaired


@lru_cache(None)
def common(a, b):
    """Longest run of colours that both groups show in the same order, gaps allowed."""
    last = [0]*(len(b)+1)
    for x in a:
        row = [0]
        for j, y in enumerate(b):
            row.append(last[j]+1 if x == y else max(last[j+1], row[j]))
        last = row
    return last[-1]


def rank_fit(a, b):
    """Rank correlation of the numbers in the same places."""
    at = [i for i in range(len(a)) if a[i] is not None and b[i] is not None]
    if len(at) < 4:
        return None
    def ranks(v):
        return [sum(y < x for y in v)+(sum(y == x for y in v)-1)/2 for x in v]
    x, y = ranks([a[i] for i in at]), ranks([b[i] for i in at])
    mx, my = sum(x)/len(x), sum(y)/len(y)
    sx, sy = sum((v-mx)**2 for v in x), sum((v-my)**2 for v in y)
    return sum((p-mx)*(q-my) for p, q in zip(x, y))/(sx*sy)**.5 if sx and sy else None


def parts(g, others):
    """How much better g fits the others turned round than as recorded: colours, numbers, side cords. Above 0: turned is better."""
    mean = lambda v: sum(v)/len(v) if v else 0
    col = [tuple(c[1] for c in x) for x in (g, *others)]
    colour = mean([(common(col[0][::-1], h)-common(col[0], h))/min(len(h), len(g)) for h in col[1:]])
    same = [h for h in others if len(h) == len(g)]
    num, side = [c[2] for c in g], [c[3] for c in g]
    fit = [(rank_fit(num[::-1], [c[2] for c in h]), rank_fit(num, [c[2] for c in h])) for h in same]
    number = mean([(t-r)/2 for t, r in fit if t is not None and r is not None])
    sides = mean([(sum(s == c[3] for s, c in zip(side[::-1], h))-sum(s == c[3] for s, c in zip(side, h)))/len(g) for h in same])
    return colour, number, sides


def pieces(k, groups):
    """[(kind, [index of each group])] for the pieces to test."""
    out, used = [], set()
    first = {g[0][0]: i for i, g in enumerate(groups)}
    for p in NOTED.get(k, []):
        if p == "fragment 1":
            at = [i for i, g in enumerate(groups) if all(c[4] == "V" for c in g)]
        else:
            at = [first[n] for n in p]
        at = [i for i in at if len(groups[i]) >= 4]
        if at:
            out.append(("noted", at))
            used |= set(at)
    ties = Counter(c[4] for g in groups for c in g if c[4] in ("R", "V"))
    if len(ties) == 2:
        rare = min(ties, key=ties.get)
        odd = [len(g) >= 4 and sum(c[4] == rare for c in g) >= .9*len(g) for g in groups]
        for flag, run in groupby(range(len(groups)), key=lambda i: odd[i]):
            run = list(run)
            if flag and not used & set(run) and (k, groups[run[0]][0][0]) != SEEN:
                out.append(("tied the rarer way", run))
    return out


def survey(khipus):
    """Reference scores {khipu: {index: score}} for khipus whose columns keep their order, and the pieces."""
    ref, todo, unclear = {}, [], []
    for k, groups in khipus.items():
        ps = pieces(k, groups)
        out = {i for _, at in ps for i in at} | {i for i, g in enumerate(groups) if (k, g[0][0]) == SEEN}
        rest = [i for i, g in enumerate(groups) if len(g) >= 4 and i not in out]
        score = {i: sum(parts(groups[i], [groups[j] for j in rest if j != i])) for i in rest} if len(rest) >= 5 else {}
        clear = len(rest) >= 5 and sum(v < 0 for v in score.values()) >= .75*len(rest)
        if clear:
            ref[k] = score
        for kind, at in ps:
            (todo if clear else unclear).append((k, kind, at))
    return ref, todo, unclear


def runs(score, n):
    """Mean score of every run of n neighbouring reference groups."""
    at = sorted(score)
    return [(at[i], sum(score[j] for j in at[i:i+n])/n) for i in range(len(at)-n+1) if at[i+n-1]-at[i] <= 2*n]


def chance(ref, n, x):
    pool = [v for k in ref for _, v in runs(ref[k], n)]
    return (1+sum(v >= x-1e-9 for v in pool))/(1+len(pool)), len(pool)


def outline(khipus, repaired, ref, todo, unclear):
    print(len(khipus), "khipus; order repaired from the database for", len(repaired), repaired)
    print("Khipus whose columns keep their order:", len(ref), "with", sum(map(len, ref.values())), "reference groups; as recorded fits better in",
          sum(v < 0 for s in ref.values() for v in s.values()))
    name = lambda k, at: f"{k} {khipus[k][at[0]][0][0]}-{khipus[k][at[-1]][-1][0]} ({len(at)})"
    for kind in ("noted", "tied the rarer way"):
        print(f"Pieces {kind}: testable", [name(k, at) for k, w, at in todo if w == kind], "| cannot tell", [name(k, at) for k, w, at in unclear if w == kind])


def verdicts(ref, items):
    """[(p, higher than every run of that length on its own khipu, score)]"""
    out = []
    for k, n, x in items:
        own = [v for _, v in runs(ref[k], n)]
        out.append((chance(ref, n, x)[0], all(x > v for v in own), x))
    return out


def power(khipus, repaired, ref, todo, unclear):
    m = len(todo)
    for only in (False, True):
        hit = n = 0
        for k in ({k for k, *_ in todo} if only else ref):
            groups = khipus[k]
            for i in ref[k]:
                less = {kk: ({j: v for j, v in s.items() if j != i} if kk == k else s) for kk, s in ref.items()}
                x = -ref[k][i]                                  # turning a group round changes the sign of its score
                p, top, _ = verdicts(less, [(k, 1, x)])[0]
                n += 1
                hit += x > 0 and top and p < .05/m
        print(f"One group turned round on purpose, {'khipus with a piece to test' if only else 'all usable khipus'}: found {hit} of {n} ({hit/n:.0%}) at p < 0.05/{m}")


def test(khipus, repaired, ref, todo, unclear):
    rows = []
    for k, kind, at in todo:
        rest = [khipus[k][j] for j in ref[k]]
        ps = [parts(khipus[k][i], rest) for i in at]
        rows.append((k, kind, at, ps, sum(map(sum, ps))/len(ps)))
    v = verdicts(ref, [(k, len(at), x) for k, _, at, _, x in rows])
    order = sorted(range(len(rows)), key=lambda i: v[i][0])
    worst = 0
    for step, i in enumerate(order):
        k, kind, at, ps, x = rows[i]
        p, top, _ = v[i]
        worst = max(worst, min(1, p*(len(rows)-step)))
        own = ref[k].values()
        c, n, s = (sum(q[j] for q in ps)/len(ps) for j in range(3))
        print(f"{k:7} {khipus[k][at[0]][0][0]:>5}-{khipus[k][at[-1]][-1][0]:5} {kind:19} groups {len(at)}, turned better in {sum(sum(q) > 0 for q in ps)} | score {x:+.2f} "
              f"(colours {c:+.2f} numbers {n:+.2f} sides {s:+.2f}) | others on khipu {min(own):+.2f} to {max(own):+.2f} | p {p:.4f} Holm {worst:.3f}{' BACK TO FRONT' if x > 0 and top and worst < .05 else ''}")


def scan(khipus, repaired, ref, todo, unclear):
    print("Exploratory: reference groups that fit better turned round, best first")
    rows = []
    for k, s in ref.items():
        for i, x in s.items():
            if x > 0:
                rows.append((x, k, i, parts(khipus[k][i], [khipus[k][j] for j in s if j != i])))
    for x, k, i, (c, n, d) in sorted(rows, reverse=True)[:25]:
        print(f"  {k:7} {khipus[k][i][0][0]}-{khipus[k][i][-1][0]} size {len(khipus[k][i])} place {i+1} of {len(khipus[k])} | {x:+.2f} (colours {c:+.2f} numbers {n:+.2f} sides {d:+.2f})")
    print("Pieces with their own catalogue number, compared with their sibling:")
    for f in FAMILIES:
        ks = [k for k in khipus if k.replace("_", "")[:-1] == f and k[-1] in "ABCDEFG"]
        for a in ks:
            for b in ks:
                ga, gb = ([g for g in khipus[x] if len(g) >= 4] for x in (a, b))
                if a < b and ga and gb:
                    s = [sum(parts(g, gb)) for g in ga]
                    print(f"  {a} ({len(ga)} groups) against {b} ({len(gb)}): turned better in {sum(v > 0 for v in s)}, as recorded in {sum(v < 0 for v in s)}, mean {sum(s)/len(s):+.2f} | columns keep order: {a in ref}, {b in ref}")


# >>> Added after the results
def fragment(khipus, *_):
    """UR263: do colours and numbers run the other way inside the clusters of fragment 1? Clusters of two or more cords."""
    import random
    rng = random.Random(1)
    groups = [g for g in khipus["UR263"] if len(g) > 1]
    one, rest = [g for g in groups if g[0][4] == "V"], [g for g in groups if g[0][4] == "R"]
    place = lambda g: [2*i/(len(g)-1)-1 for i in range(len(g))]                 # -1 first cord, +1 last cord
    where = defaultdict(list)
    for g in rest:
        for x, c in zip(place(g), g):
            where[c[1]].append(x)
    usual = {c: sum(v)/len(v) for c, v in where.items() if len(v) >= 4}
    print(f"UR263: {len(one)} clusters in fragment 1, {len(rest)} in fragments 2 and 3. Mean place of each colour (-1 first, +1 last):")
    for c in sorted(usual, key=usual.get):
        own = [x for g in one for x, d in zip(place(g), g) if d[1] == c]
        print(f"  {c:3} fragments 2 and 3 {usual[c]:+.2f} ({len(where[c])} cords) | fragment 1 {sum(own)/len(own) if own else 0:+.2f} ({len(own)})")
    def colour(g):
        return sum(x*usual.get(d[1], 0) for x, d in zip(place(g), g))
    def largest(g):
        v = [(d[2], x) for x, d in zip(place(g), g) if d[2] is not None]
        top = [x for n, x in v if v and n == max(v)[0]]
        return sum(top)/len(top) if len({n for n, _ in v}) > 1 else 0
    def flips(v):
        v = [x for x in v if x]
        t = sum(v)
        draws = [sum(x if rng.random() < .5 else -x for x in v) for _ in range(20000)]
        return sum(v)/len(v), sum(x < 0 for x in v), sum(x > 0 for x in v), (1+sum(d <= t+1e-9 for d in draws))/20001, (1+sum(d >= t-1e-9 for d in draws))/20001
    m, neg, pos, lo, hi = flips([colour(g) for g in one])
    print(f"  colours: fragment 1 runs against the others in {neg} clusters, with them in {pos}, p against {lo:.4f}, p with {hi:.4f}")
    for name, gs in (("fragment 1", one), ("fragments 2 and 3", rest)):
        m, neg, pos, lo, hi = flips([largest(g) for g in gs])
        print(f"  largest known number, {name}: nearer the first cord in {neg}, nearer the last in {pos}, p first {lo:.4f}, p last {hi:.4f}")


def ur087(khipus, *_):
    """UR087: the first four rows of six against the rest. Accounts run four rows on (Bonilla, P35)."""
    side = defaultdict(int)
    with (DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["kfg_id"] == "UR087" and r["nivel"] == "1":
                side[r["padre"]] += int(float(r["valor"] or 0))
    rows = [[(c[2], side[c[0]]) for c in g[i:i+6]] for g in khipus["UR087"] if len(g) % 6 == 0 for i in range(0, len(g), 6)]
    top = lambda r: [i+1 for i in range(6) if (r[i][0] or 0) == max(c[0] or 0 for c in r)]
    print("UR087:", len(rows), "rows of six. Largest number in place, rows 1 to 4:", [top(r) for r in rows[:4]], "| later rows:", Counter(str(top(r)) for r in rows[4:]))
    print("  first place, later rows:", Counter(r[0][0] for r in rows[4:]), "| sixth place:", Counter(r[5][0] for r in rows[4:]))
    def miss(x, y):
        n = lambda *v: None in v
        return (None if n(x[1][0], x[2][0], y[1][0]) else x[1][0]+x[2][0]-sum(y[1]), None if n(x[3][0], x[4][0], y[3][0]) else x[3][0]+x[4][0]-sum(y[3]),
                None if n(x[5][0], y[4][0]) else x[5][0]-y[4][0])
    later = [miss(a, b) for a, b in zip(rows[4:], rows[8:])]
    print("  exact four rows on, later rows (2+3, 4+5, 6):", [f"{sum(m[j] == 0 for m in later)} of {sum(m[j] is not None for m in later)}" for j in range(3)])
    for name, o in (("as recorded", (0, 1, 2, 3, 4, 5)), ("turned round", (5, 4, 3, 2, 1, 0)), ("3 and 4 swapped", (0, 1, 3, 2, 4, 5))):
        print(f"  rows 1 to 4 {name}: misses", [miss([rows[i][j] for j in o], rows[i+4]) for i in range(4)])
# <<<


if __name__ == "__main__":
    khipus, repaired = load()
    state = (khipus, repaired, *survey(khipus))
    for stage in sys.argv[1:] or ["outline", "power", "test", "scan"]:
        {"outline": outline, "power": power, "test": test, "scan": scan, "fragment": fragment, "ur087": ur087}[stage](*state)
