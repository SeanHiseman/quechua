"""Do khipus from different places fill in one form of nine places? Run: python studies/nine-place-form/form.py layout|power|test|seen"""
import random
import re
import sqlite3
import statistics as st
import sys
from collections import Counter
from math import exp, log
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HERE / x) for x in ("turned-pieces", "kh0049-reading", "repeated-lists")]
sys.dont_write_bytecode = True
import lists                                                    # families of copies
import reading                                                  # the rebuilt table of KH0049
import turned                                                   # loader with the right cord order

SOURCE = "UR223"                                                # KH0461; the profile is built from this one and KH0049
UNITS = [["UR1140", "UR1136"], ["HP056"], ["UR114"]]            # new khipus; neighbours in one museum count as one
SEEN = ["HP030", "HP010", "UR085", "QU002"]                     # compared with the profile before the rules were written
NEED_SETS, NEED_CORDS, ROUNDS = 3, 6, 20000
KHIPUS = turned.load()[0]


def mean(v):
    v = list(v)
    return sum(v)/len(v)


def corr(a, b):
    p, q = mean(a), mean(b)
    up = sum((x-p)*(y-q) for x, y in zip(a, b))
    down = (sum((x-p)**2 for x in a)*sum((y-q)**2 for y in b))**.5
    return up/down if down else 0


def rows(k, sizes=(9,)):
    """sets of nine (eight, ten): one group, or a group of 18 or 27 cut in nines"""
    for g in KHIPUS[k]:
        if len(g) in sizes:
            yield g
        elif 9 in sizes and len(g) in (18, 27):
            yield from (g[i:i+9] for i in range(0, len(g), 9))


def side(g):
    """L or R if the cords two places from the left or right end form a coloured pair, by colour alone"""
    n, c = len(g), [re.sub(r"\([^)]*\)|\s", "", x[1]) for x in g]
    found = ""
    for a, name in ((2, "L"), (n-4, "R")):
        rest = c[:a]+c[a+2:]
        if c[a] and c[a+1] and c[a] not in rest and c[a+1] not in rest and 2*max(Counter(rest).values()) >= n-2:
            found += name
    return found


def sets(k):
    """numbers of every set with a pair, turned so that the pair is at places 3 and 4"""
    return [[x[2] for x in (g if side(g) == "L" else g[::-1])] for g in rows(k) if side(g) in ("L", "R")]


def profile(table):
    """typical size of places 2 to 9 on a log scale, against the middle one of each set; None if too little is left"""
    logs = []
    for s in table:
        v = [None if x is None else log(x+1) for x in s[1:]]
        known = [x for x in v if x is not None]
        if len(known) >= NEED_CORDS and any(known):
            m = st.median(known)
            logs.append([None if x is None else x-m for x in v])
    cols = [[r[i] for r in logs if r[i] is not None] for i in range(8)]
    return [st.median(c) for c in cols] if len(logs) >= NEED_SETS and all(cols) else None


def form():
    """the profile: mean of KH0049 (groups 3 to 6, which are no totals) and KH0461"""
    t = reading.table4()
    a = [t[g][i:i+9] for g in (3, 4, 5, 6) for i in (0, 9)]
    b = sets(SOURCE)
    pa, pb = profile(a), profile(b)
    noise = st.pstdev([x-y for x, y in zip(pa, pb)])/2**.5      # how far one khipu strays from the common profile
    inside = []                                                 # and one set from its khipu
    for p, tab in ((pa, a), (pb, b)):
        for s in tab:
            v = [None if x is None else log(x+1) for x in s[1:]]
            known = [x for x in v if x is not None]
            if len(known) >= NEED_CORDS:
                m = st.median(known)
                inside += [x-m-y for x, y in zip(v, p) if x]
    return [(x+y)/2 for x, y in zip(pa, pb)], pa, pb, noise, st.pstdev(inside)


def ordinary():
    """profiles of khipus with sets of nine and no pair, larger end first; one khipu of each family"""
    out, families = {}, set()
    for k in sorted(KHIPUS):
        if any(side(g) for g in rows(k)) or k in SEEN or k in ("AS038", "HP036", "KH0049", "UR122"):
            continue
        tab = [[x[2] for x in g] for g in rows(k)]
        ends = [[log(s[i]+1) for s in tab if s[i] is not None] for i in (0, 8)]
        if not all(ends):
            continue
        if mean(ends[0]) < mean(ends[1]):
            tab = [s[::-1] for s in tab]
        family = next((i for i, f in enumerate(lists.FAMILIES) if k in f), k)
        p = profile(tab)
        if p and family not in families:
            families.add(family)
            out[k] = p
    return out


def score(units, P):
    return mean(mean(corr(p, P) for p in u) for u in units)


FREE = {"all places": range(8), "pair kept": (0, 3, 4, 5, 6, 7), "places 2-4 kept": (3, 4, 5, 6, 7)}


def luck(units, P, others, rng, n=ROUNDS):
    """scores of chance: three ways of shuffling the places, and ordinary khipus in their stead"""
    def shuffled(p, free):
        q, at = list(p), list(free)
        rng.shuffle(at)
        for i, j in zip(free, at):
            q[i] = p[j]
        return q
    out = {name: [score([[shuffled(p, free) for p in u] for u in units], P) for _ in range(n)] for name, free in FREE.items()}
    rs = [corr(p, P) for p in others.values()]
    out["ordinary nines"] = [mean(mean(x) for x in cut) for cut in (draw(rs, units, rng) for _ in range(n))]
    return out


def draw(rs, units, rng):
    picked = iter(rng.sample(rs, sum(map(len, units))))
    return [[next(picked) for _ in u] for u in units]


def p_values(units, P, others, rng, n=ROUNDS):
    s = score(units, P)
    return s, {name: (1+sum(x >= s-1e-12 for x in v))/(1+n) for name, v in luck(units, P, others, rng, n).items()}


COUNTED = ("all places", "pair kept", "ordinary nines")


def usable():
    return [[k for k in u if profile(sets(k))] for u in UNITS if any(profile(sets(k)) for k in u)]


def layout():
    db = sqlite3.connect(f"file:{(turned.DATA / 'khipu.db').as_posix()}?mode=ro", uri=True)
    about = {a.replace(" ", "_"): b for a, *b in db.execute("select INVESTIGATOR_NUM, OKR_NUM, PROVENANCE, MUSEUM_NAME, MUSEUM_NUM, CREATED_BY from khipu_main")}
    print("khipu, size, sets, with pair (left, right), broken cords in them, who and where")
    for n in (8, 9, 10):
        for k in sorted(KHIPUS):
            gs = list(rows(k, (n,)))
            hit = [g for g in gs if side(g) in ("L", "R")]
            if len(hit) >= NEED_SETS:
                print(f"{k:8} {n:3} {len(gs):3} {len(hit):3}", dict(Counter(map(side, hit))), sum(x[2] is None for g in hit for x in g), about.get(k))
    print("usable new khipus:", usable(), "| ordinary nines:", len(ordinary()))


def power():
    P, pa, pb, between, inside = form()
    print("places 2 to 9, log scale, profile:", *(f"{x:+.2f}" for x in P))
    print(f"   KH0049 {[round(exp(x), 2) for x in pa]}, KH0461 {[round(exp(x), 2) for x in pb]}, agreement {corr(pa, pb):.2f}; noise between {between:.2f}, inside {inside:.2f}")
    others, units = ordinary(), usable()
    rs = sorted(corr(p, P) for p in others.values())
    print(f"   {len(rs)} ordinary khipus agree with it at {mean(rs):+.2f} on average, highest {rs[-1]:.2f}")
    scale = {k: [(st.median(log(x+1) for x in s[1:] if x is not None), [x is None for x in s]) for s in sets(k) if sum(x is not None for x in s[1:]) >= NEED_CORDS]
             for u in units for k in u}                         # sizes and gaps of the real khipus, never printed
    for name, size in (("no form, only noise", None), ("half the noise", .5), ("noise as between KH0049 and KH0461", 1), ("twice the noise", 2), ("three times", 3)):
        rng, hits, body = random.Random(1), 0, 0
        for _ in range(200):
            fake = []
            for u in units:
                fake.append([])
                for k in u:
                    own = [(rng.gauss(0, between*size)+x) if size else rng.gauss(0, st.pstdev(P)) for x in P]
                    tab = [[0]+[None if gone else max(0, round(exp(m+x+rng.gauss(0, inside*(size or 1)))-1)) for x, gone in zip(own, lost[1:])] for m, lost in scale[k]]
                    fake[-1].append(profile(tab) or [0]*8)
            p = p_values(fake, P, others, rng, 400)[1]
            hits += all(p[c] < .05 for c in COUNTED)
            body += p["places 2-4 kept"] < .05
        print(f"{name:38} one form found {hits/2:5.1f}%   places 5-9 alone {body/2:5.1f}%")


def report(units, names, P, others):
    s, p = p_values(units, P, others, random.Random(2))
    print(f"{names:38} {s:+.2f}  " + "  ".join(f"{k} p={v:.4f}" for k, v in p.items()))


def test():
    P, others, units = form()[0], ordinary(), usable()
    prof = {k: profile(sets(k)) for u in units for k in u}
    print("profile      ", *(f"{exp(x):5.2f}" for x in P))
    for k, p in prof.items():
        body = corr(p[3:], P[3:])
        print(f"{k:8} {len(sets(k)):3} ", *(f"{exp(x):5.2f}" for x in p), f"  agreement {corr(p, P):+.2f}, places 5-9 {body:+.2f}, agree each other",
              *(f"{j} {corr(p, q):+.2f}" for j, q in prof.items() if j > k))
    report([[prof[k] for k in u] for u in units], "all", P, others)
    for out in prof:
        left = [[k for k in u if k != out] for u in units]
        report([[prof[k] for k in u] for u in left if u], "without "+out, P, others)
    for k in [SOURCE, *prof]:                                   # is the pair a mere divider, or does it hold amounts?
        t = sets(k)
        pair, rest = ([x for s in t for x in s[a:b] if x is not None] for a, b in ((2, 4), (4, 9)))
        print(f"{k:8} numbers on the pair: {sum(x > 0 for x in pair)} of {len(pair)} whole cords, typical {st.median(pair)}; places 5-9: {sum(x > 0 for x in rest)} of {len(rest)}, typical {st.median(rest)}")


def seen():
    P = form()[0]
    for k in SEEN:
        p = profile(sets(k)) or profile([[x[2] for x in g] for g in rows(k)])
        print(f"{k:8}", "too few sets" if not p else " ".join(f"{exp(x):5.2f}" for x in p)+f"  agreement {corr(p, P):+.2f}, places 5-9 {corr(p[3:], P[3:]):+.2f}")


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["layout", "power", "test", "seen"]:
        print(f"== {stage}")
        globals()[stage]()
