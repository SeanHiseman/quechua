"""Read KH0049 (AS038) from end to end. Run from the repository root: python studies/kh0049-reading/reading.py [table] [sides] [power] [real]"""
import csv
import itertools
import math
import random
import re
import statistics as st
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

# The Aschers' own reading (Databook 1978, AS38, pp. 198-214), read from the scan. Main cords: only where it differs from the file.
ASCHER_MAIN = {28: 10534, 30: 4714, 39: 2254, 41: 1477, 45: 1243, 46: 6036, 61: 686, 79: 1615, 104: 840, 106: 1044}
# Side cords: colour and value, in order. "?" = broken. 21 and 22 are the Aschers' loose fragments 3 and 2. 31, 36 and 49 are noted below.
ASCHER_SIDE = """19 B150 W321 B790 W11 GG5 RL18 BD? BS586|20 B1 B19 BS18|21 B8 W5 B41 GG2 BS10|22 B13 BS13|23 B2 W3 B13 BS19|24 B2 W3 B41 GG1 BS15
25 B4 W6 B24 BS14|26 B1 W13 B1 BS22|27 W2 B3|28 B10 W282 B534 W12 GG6 RL18 BD? BS374|29 W2 B3 B14 B11|30 B2 W3 B28 GG1 BS20|31 B1 B3 BS6
32 B2 W4 B12 BS9|33 B2 W6 B13 BS12|34 B3 W6 B28 GG1 BS15|35 W5 GG2 B20 BS6|37 B:W77 W162 B43 B328 W11 GG2 RL4 BD? BS281|38 B9 BS1|39 W2 B21 BS1
40 B6|41 W1 B7|42 B1 W3 B25 W1|43 B2 W3 B14 BS1|44 W9 B5|46 B:W0 B29 W130 B158 GG2 RL4 BD? BS139|47 W1 B4|48 W1 B6|50 B1 W4 B7 BS4|51 B1 W5 B2
52 B1 W3 B14 BS1|53 W3 B12 GG2|54 B2|55 B117 B30 W50 GG1 RL2 BS44|57 B1 W1 B1|64 B23 W30 B45 GG1 RL2 BS43|66 B1 W1|73 B? B17 W47 BS149 B177 RL4 GG1
74 B5|75 B1 B15 W0 GG0 BS4|76 B6 B1|77 B1 B2|78 B1 B5 BS1|79 B1 W1 B5|80 W2 B8|81 W2 B2|82 B18 W44 B137 RL5 GG2 BS90|83 B:W1 GG27 B7 B2|84 B13 GG1
86 BD:W1 B1|87 B6 BD:W3|88 B1 W1 B9 GG1|89 B2|90 W1 B1|91 RL:GG94 B71 W62 B168 B8 GG1 BS212|92 B:W2 B1 B5 BS18|93 B:W1 B6 W2 B4 GG1 BS5
95 B1 W1 B4 BS17|96 B11 GG1 BS14|97 B1 W5 B2 B13|98 B1 W2 B10 BS1|99 B1|100 B? B? BS13 RL:GG15 B30 W88 GG1 B7 W1|101 B:W1 B3 W1 B3 B9
102 B2 W1 B8 BS20|103 B2 BS6|104 B5 BS5|105 B1 B5 BS12|106 B1 W2 B5 BS4|107 W2 B6 BS6"""


def mean(v):
    v = list(v)
    return sum(v)/len(v)


def sd(v):
    m = mean(v)
    return math.sqrt(sum((x-m)**2 for x in v)/len(v))


def corr(a, b):
    p, q = mean(a), mean(b)
    return sum((x-p)*(y-q) for x, y in zip(a, b))/max(len(a)*sd(a)*sd(b), 1e-12)


def load(k="KH0049"):
    """main cord number -> row, and side cords of each in order"""
    main, side = {}, {}
    with (ROOT / "data/maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["kh_id"] == k and (m := re.fullmatch(r"p(\d+)(s\d+)?", r["cuerda"])):
                n, v = int(m[1]), int(float(r["valor"] or 0))
                if m[2]:
                    side.setdefault(n, []).append((r["color"], None if r["terminacion"] == "B" or (v == 0 and float(r["largo"]) < 5) else v, v, r["largo"]))
                else:
                    main[n] = (r["color"], v, r["terminacion"])
    return main, side


def ascher():
    out = {}
    for x in ASCHER_SIDE.replace("\n", "|").split("|"):
        n, *c = x.split()
        out[int(n)] = [(m[1], None if m[2] == "?" else int(m[2])) for m in (re.fullmatch(r"([A-Z:]+?)(\d+|\?)", y) for y in c)]
    return out


def cord(group, place):
    return 18*(group-1)+place


# Each side cord's column, worked out from order and sums: X = not carried into group 2. A "!" marks a cord whose colour name does not fit its column,
# "^" one that hangs out of order, "?" a broken one. Values are the better of the two readings; the ones that differ are listed by table().
COLS = ("B1", "W1", "B2", "W2", "GG", "RL", "BS")
SLOTS = """19 B1:150 W1:321 B2:790 W2:11 GG:5 RL:18 BS:586|37 X:77 W1:162 B1:43 B2:328 W2:11 GG:2 RL:4 BS:281|55 B2^:117 B1:30 W1:50 GG:1 RL:2 BS:44
73 X?:10 B1:17 W1:47 BS:149 B2^:177 RL:4 GG:1|91 X:94 B1:61 W1:62 B2:168 RL!:8 GG:1 BS:212|20 B1:1 B2:19 BS:18|38 B2:9 BS:1|74 B2:5|92 X:2 B1:1 B2:5 BS:18
21 B1:8 W1:5 B2:41 GG:2 BS:10|39 W1:2 B2:21 BS:1|57 B1:1 W1:1 B2:1|75 B1:1 B2:15 W1:0 GG:0 BS:4|93 X:1 B1:6 W1:2 B2:4 GG:1 BS:5
22 B2:13 BS:13|40 B2:6|76 B2:6 B1:1|94 B2:2|23 B1:2 W1:3 B2:13 BS:19|41 W1:1 B2:7|77 B1:1 B2:2|95 B1:1 W1:1 B2:4 BS:19
24 B1:2 W1:3 B2:41 GG:1 BS:15|42 B1:1 W1:3 B2:25 W2:1|78 B1:1 B2:5 BS:1|96 B2:11 GG:1 BS:14|25 B1:4 W1:6 B2:24 BS:14|43 B1:2 W1:3 B2:14 BS:1
79 B1:1 W1:1 B2:5|97 B1:1 W1:2 B2:5 BS:13|26 B1:1 W1:13 B2:22 BS:1|44 W1:9 B2:5|80 W1:2 B2:8|98 B1:1 W1:2 B2:10 BS:1|27 W1:2 B2:3|81 W1:2 B2:2|99 B2:1
28 B1:100 W1:282 B2:534 W2:12 GG:6 RL:18 BS:374|46 X:0 B1:29 W1:130 B2:158 GG:2 RL:4 BS:139|64 B1:23 W1:30 B2:45 GG:1 RL:2 BS:43
82 B1:18 W1:44 B2:137 RL:5 GG:2 BS:90|100 B2?:100 BS:102 X:15 B1:30 W1:88 GG:1 RL!:7 W2:1|29 B1:3 W1:2 B2:14 BS!:11|47 W1:1 B2:4|83 X:1 X:27 B2:7 BS!:2
101 X:1 B1:3 W1:1 B2:3 BS:9|30 B1:2 W1:3 B2:28 GG:1 BS:20|48 W1:1 B2:6|66 B2^:1 W1:1|84 B2:13 GG:1|102 B1:2 W1:1 B2:8 BS:20
31 B1:1 B2:3 BS:6|49 B2:3|103 B1:1 BS:6|32 B1:2 W1:4 B2:12 BS:9|50 B1:1 W1:4 B2:7 BS:4|86 X:1 B1:1|104 B2:5 BS:5
33 B1:2 W1:6 B2:13 BS:12|51 B1:1 W1:5 B2:2|87 B2:6 X:3|105 B1:1 B2:5 BS:12|34 B1:3 W1:6 B2:28 GG:1 BS:15|52 B1:1 W1:3 B2:14 BS:1
88 B1:1 W1:1 B2:9 GG:1|106 X?:0 B1:1 W1:2 B2:5 BS:14|35 W1:5 GG:2 B2:20 BS:6|53 W1:3 B2:12 GG:2|89 B2:2|107 W1:2 B2:6 BS:6|36 B1!:2 W1:1 B2:1|54 B1:2|90 W1:1 B2:1"""
RESTORED = {3: 5499, 4: 3556, 12: 6213, 21: 3345, 22: 2071}      # broken on the khipu: from the sums; fragments agree
BEST = {79: 1615}                                                # the Aschers and UR122 against the file; with it place 7 adds up

# Huanuco 1562, the two halves of the province in volume II, copied from p190_padrones_huanuco.py (Ortiz de Zuniga, pp. 262-265 of the PDF).
# class: (men, women), living. Order: married, widowed, single, 7 to 12 or 14, 3 to 7, under 3, old but working, very old
MITMAES = [(208, 208), (8, 31), (84, 94), (85, 64), (68, 63), (71, 69), (14, 59), (1, 25)]
YACHAS = [(184, 184), (7, 14), (52, 61), (51, 43), (58, 61), (50, 52), (4, 25), (3, 20)]
AGES = [(27.7, 8.6, 7.5, 6.7, 5.9, 5.2, 4.7, 4.2, 29.6), (20, 7.7, 8.6, 7.5, 6.7, 19.9, 13.2, 5.5, 10.8)]  # two sets of nine age bands, from the earlier screen
# the dead and the living by class, both halves of the province together (married women left out, as in p196)
DEAD = {"married men": (13+11, 208+184), "single men, widowers": (10+3, 84+8+52+7), "single women, widows": (2+4, 94+31+61+14), "children 3 to 14": (7+2+14+6+17, 85+64+68+63+51+43+58+61),
        "under 3": (16+14+10+1, 71+69+50+52), "old, working": (3+5+2, 14+59+4+25), "very old": (7+15+12+12+3, 1+25+3+20)}
# villages of volume II: dead and living as the headman gave them
VILLAGES = {"Curamarca": (52, 59), "Quilcay": (16, 79), "Guarapa": (7, 105), "Cochamarca": (4, 64), "Xigual": (25, 104), "Pachacoto": (2, 155), "Ananpillao": (2, 33)}


def table4():
    """rows g1..g6, 18 places, best values; the cord left out of group 4 put in as 0 at place 13"""
    main = load()[0]
    v = {n: RESTORED.get(n, BEST.get(n, main[n][1])) for n in main}
    rows = {g: [v[cord(g, i)] for i in range(1, 19)] for g in range(1, 7)}
    rows[4] = rows[4][:12]+[0]+rows[4][12:17]
    return rows


def slots():
    out = {}
    for x in SLOTS.replace("\n", "|").split("|"):
        n, *c = x.split()
        out[int(n)] = [(m[1], m[2], int(m[3])) for m in (re.fullmatch(r"(\w+)([!^?]?):(\d+)", y) for y in c)]
    return out


SIDE = slots()


def side_sum(n, col=None):
    return sum(v for c, f, v in SIDE.get(n, []) if (c == col if col else True))


def table():
    t, sl, (main, side), A = table4(), slots(), load(), ascher()
    print("place", *(f"{'g'+str(g):>6}" for g in t), " g1-(g2+g3)  g2-(g4+g5+g6)")
    for i in range(18):
        print(f"{i+1:5}", *(f"{t[g][i]:6}" for g in t), f"{t[1][i]-t[2][i]-t[3][i]:8} {t[2][i]-t[4][i]-t[5][i]-t[6][i]:12}")
    print("main cords where the Aschers read something else (file, Aschers):", {n: (main[n][1], v) for n, v in ASCHER_MAIN.items()})
    for n, c in sl.items():                                       # every value used must stand in one of the two readings
        seen = [v for _, _, v, _ in side.get(n, [])]+[v for _, v in A.get(n, [])]
        assert all(v in seen or f == "?" for _, f, v in c), n   # p100: a broken cord, one knot left at the height of the hundreds
        if n not in (21, 22) and [v for _, _, v in c] != [v for _, _, v, _ in side[n]]:
            print(f"   p{n}: used {[v for _, _, v in c]}, file {[v for _, _, v, _ in side[n]]}, Aschers {[v for _, v in A.get(n, [])]}")
    hit, miss = 0, []
    for i in range(1, 19):
        line = []
        for c in COLS:
            p = [side_sum(cord(g, i), c) for g in (3, 4, 5, 6)]
            total = side_sum(cord(2, i), c)
            if total or any(p):
                line.append(f"{c} {total}={'+'.join(map(str, p))}{'' if total == sum(p) else f' [{total-sum(p):+}]'}")
                hit += total == sum(p)
                if total != sum(p):
                    miss.append((i, c, total-sum(p)))
        print(f"   {i:2}", "; ".join(line))
    print("side sums exact:", hit, "of", hit+len(miss), "| misses (place, column, total less parts):", miss)
    print("colour name does not fit:", [(n, c, v) for n, x in sl.items() for c, f, v in x if f == "!"], "| out of order:", [(n, c, v) for n, x in sl.items() for c, f, v in x if f == "^"])
    print("not carried into group 2:", [(n, v) for n, x in sl.items() for c, f, v in x if c == "X"])


def sides():
    t = table4()
    print("S1 steady share: places 1 and 10 of groups 3 to 6")
    cells = [(g, i) for i in (1, 10) for g in (3, 4, 5, 6)]
    m = [t[g][i-1] for g, i in cells]
    use = {c: [None if (c, g, i) == ("B2", 6, 10) else side_sum(cord(g, i), c) for g, i in cells] for c in ("B1", "W1", "B2", "BS")}
    spread = lambda mains: mean(sd([math.log(x/y) for x, y in zip(v, mains) if x is not None]) for v in use.values())
    obs = spread(m)
    null = [spread(p) for p in itertools.permutations(m)]
    for c, v in use.items():
        q = [(x, y) for x, y in zip(v, m) if x is not None]
        r = sum(x for x, _ in q)/sum(y for _, y in q)
        print(f"   {c}: share {r:.2%}; by cell", " ".join("lost" if x is None else f"{x/y:.2%}" for x, y in zip(v, m)), f"| scatter against chance {sum((x-r*y)**2/(r*(1-r)*y) for x, y in q)/(len(q)-1):.1f} times")
    print(f"   spread of log share {obs:.3f}; main cords shuffled: median {st.median(null):.3f}, p = {sum(x <= obs+1e-12 for x in null)/len(null):.5f}")
    print("S2 share by place")
    wins = 0
    for g in (3, 4, 5, 6):
        sh = [side_sum(cord(g, i if g != 4 or i < 13 else i-1))/t[g][i-1] if t[g][i-1] else 0 for i in range(1, 19)]
        wins += (sh[0] > max(sh[1:9]))+(sh[9] > max(sh[10:]))
        print("   g", g, " ".join(f"{x:.1%}" for x in sh))
    print("   first place has the largest share in", wins, "of 8 halves")
    print("S3 part or outside")
    for groups in ((3, 4, 5, 6), (4, 5, 6)):
        ok = [side_sum(cord(2, i), c) == sum(side_sum(cord(g, i), c) for g in groups) for i in range(1, 19) for c in COLS if side_sum(cord(2, i), c) and side_sum(cord(3, i), c)]
        print("   side cords of group 2 as sum of groups", groups, ":", sum(ok), "of", len(ok), "exact, where group 3 has that colour")
    gap = [t[2][i]-t[4][i]-t[5][i]-t[6][i] for i in range(18)]
    print("   main cords of group 2 exact without side cords:", sum(x == 0 for x in gap), "of 18; with side cords of 4 to 6 added:",
          sum(gap[i] == sum(side_sum(cord(g, i+1)) for g in (4, 5, 6)) for i in range(18)), "; taken off:", sum(gap[i] == -sum(side_sum(cord(g, i+1)) for g in (4, 5, 6)) for i in range(18)))
    print("S4 the dead at Huanuco")
    share = [sum(side_sum(cord(g, i+1 if g != 4 or i < 12 else i)) for g in (3, 4, 5, 6))/sum(t[g][i] for g in (3, 4, 5, 6)) for i in range(18)]
    whole = sum(side_sum(cord(g, i)) for g in (3, 4, 5, 6) for i in range(1, 19))/sum(map(sum, (t[g] for g in (3, 4, 5, 6))))
    dead = {k: d/(d+a) for k, (d, a) in DEAD.items()}
    vil = {k: d/(d+a) for k, (d, a) in VILLAGES.items()}
    print("   KH0049 by place:", " ".join(f"{x:.1%}" for x in share), f"| whole {whole:.1%}")
    print("   dead by class:", {k: f"{x:.1%}" for k, x in dead.items()}, "| by village:", {k: f"{x:.1%}" for k, x in vil.items()})
    print("   (a) whole inside the villages' range:", min(vil.values()) <= whole <= max(vil.values()), "| (b) classes inside the range of the 18 places:", sum(min(share) <= x <= max(share) for x in dead.values()), "of 7; places below the lowest class:", sum(x < min(dead.values()) for x in share), "of 18")


# ---- the 18 places ----
def stats(rows):
    """rows: four lists of 18. Six numbers that do not depend on the order of the classes."""
    k = len(rows[0])//2
    halves = [r[h*k:h*k+k] for r in rows for h in (0, 1)]
    tops = [h.index(max(h)) for h in halves]
    top = max(set(tops), key=tops.count)
    rest = [[x for j, x in enumerate(h) if j != top] for h in halves]
    share = [[x/max(sum(h), 1) for x in h] for h in rest]
    mid = [[st.median(share[2*r+h][j] for r in range(4)) for j in range(k-1)] for h in (0, 1)]
    lw, lb = ([math.log(max(x, 1e-5)) for x in m] for m in mid)
    cell = [share[2*r+h][j]/max(mid[h][j], 1e-5) for r in range(4) for h in (0, 1) for j in range(k-1)]
    both = [(sum(r[j] for r in rows), sum(r[j+k] for r in rows)) for j in range(k)]
    return {"agree": corr(lw, lb), "uneven": st.median(sd(h)/max(sum(h)/len(h), 1e-9) for h in rest),
            "drift": st.median(abs(math.log(max(x, 1e-3))) for x in cell), "lowest": min(cell), "same top": tops.count(top),
            "top/rest": st.median(h[top]/max(sum(h)-h[top], 1) for h in halves), "half gap": st.median(abs(math.log(max(a, 1)/max(b, 1))) for a, b in both)}


def fake(kind, rng, sizes):
    k, L = 9, lambda s: math.exp(rng.gauss(0, s))
    drift, gone = rng.uniform(.1, .6), 0
    if kind == "people":
        if rng.random() < .5:
            w = rng.random()
            tot = [sum(map(sum, x)) for x in (MITMAES, YACHAS)]
            p = [[w*a[h]/tot[0]+(1-w)*b[h]/tot[1] for a, b in zip(MITMAES, YACHAS)] for h in (0, 1)]
            j, c = rng.randrange(8), rng.uniform(.2, .8)          # eight classes in the visit, so one is split in two
            p = [x[:j]+[x[j]*c, x[j]*(1-c)]+x[j+1:] for x in p]
        else:
            a = rng.choice(AGES)
            p = [[x*L(.1) for x in a] for _ in (0, 1)]
        base = [p]*4
    else:
        sigma, gap = (rng.uniform(.2, .8), rng.uniform(.1, .6)) if kind == "places" else (rng.uniform(.3, 1.5), rng.uniform(.05, .4))
        gone, big = rng.uniform(0, .05), rng.uniform(2, 8) if rng.random() < .5 else 1

        def draw():
            u = [L(sigma)*(big if j == 0 else 1) for j in range(k)]
            return [[x*L(gap) for x in u] for _ in (0, 1)]
        one = draw()
        base = [draw() if kind == "places" and fresh else one for fresh in [rng.random() < .5]*4]
    rows = []
    for (a, b), p in zip(sizes, base):
        r = []
        for n, q in zip((a, b), p):
            q = [0 if rng.random() < gone else x*L(drift) for x in q]
            r += [round(n*x/max(sum(q), 1e-9)) for x in q]
        rows.append(r)
    return rows


KINDS = ("people", "places", "goods")


KEPT = {}


def bands(sizes, n=4000, seed=49):
    if fake in KEPT:
        return KEPT[fake]
    rng = random.Random(seed)
    out = {}
    for kind in KINDS:
        s = [stats(fake(kind, rng, sizes)) for _ in range(n)]
        out[kind] = {c: (sorted(x[c] for x in s)[n//200], sorted(x[c] for x in s)[-n//200]) for c in s[0]}
    KEPT[fake] = out
    return out


def fails(s, band):
    return [c for c, (lo, hi) in band.items() if not lo <= s[c] <= hi]


def half_sizes():
    t = table4()
    return [(sum(t[g][:9]), sum(t[g][9:])) for g in (3, 4, 5, 6)]


def power():
    sizes = half_sizes()
    b, rng = bands(sizes), random.Random(1562)
    for kind in KINDS:
        print(f"   {kind}:", {c: tuple(round(x, 2) for x in v) for c, v in b[kind].items()})
    for kind in KINDS:
        f = [stats(fake(kind, rng, sizes)) for _ in range(2000)]
        print(f"   true {kind:7}: ruled out as", {k: f"{sum(bool(fails(s, b[k])) for s in f)/len(f):.0%}" for k in KINDS},
              "| only the true one left:", f"{sum(not fails(s, b[kind]) and all(fails(s, b[k]) for k in KINDS if k != kind) for s in f)/len(f):.0%}")


def real():
    t = table4()
    rows = [t[g] for g in (3, 4, 5, 6)]
    s, b = stats(rows), bands(half_sizes())
    print("   KH0049:", {c: round(x, 2) for c, x in s.items()})
    print("   outside the band of:", {k: fails(s, b[k]) for k in KINDS})
    cut = [[x for j, x in enumerate(r) if j % 9 != 3] for r in rows]
    global fake
    whole = fake
    fake = lambda kind, rng, sizes: (lambda f, d: [[x for j, x in enumerate(r) if j % 9 != d] for r in f])(whole(kind, rng, sizes), rng.randrange(9))
    s, b = stats(cut), bands(half_sizes())
    fake = whole
    print("   without places 4 and 13:", {c: round(x, 2) for c, x in s.items()}, "| outside the band of:", {k: fails(s, b[k]) for k in KINDS})


if __name__ == "__main__":
    for stage in sys.argv[1:] or ("table", "sides", "power", "real"):
        print("==", stage)
        globals()[stage]()
