"""Are lists of seven more common than lists of six or eight? Run: python studies/sevens/sevens.py outline|power|test"""
import random
import sqlite3
import sys
from itertools import groupby
from math import comb, log
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

KNOWN = {"UR199", "AS156", "MM001"}                             # they raised the question
KINDS = ("rows of one size", "rows of one size and colours", "cords in a group", "cords of one colour")
DRAWS = 5000


def lengths(groups):
    """{kind: set of list lengths on the khipu}; rows have two cords or more."""
    size = [len(g) for g in groups]
    colours = [tuple(c[1] for c in g) for g in groups]
    runs = lambda x, ok: {len(list(g)) for key, g in groupby(x) if ok(key)}
    inside = set()
    for g in groups:
        r = [(key, len(list(x))) for key, x in groupby(c[1] for c in g)]
        if len(r) > 1:                                          # a group of one colour is counted as a group, not here
            inside |= {n for _, n in r}
    return {KINDS[0]: runs(size, lambda n: n > 1), KINDS[1]: runs(colours, lambda c: len(c) > 1), KINDS[2]: set(size), KINDS[3]: inside}


def load():
    """{khipu: (lengths, from Pachacamac)}, one khipu per family."""
    db = sqlite3.connect(f"file:{(turned.DATA / 'khipu.db').as_posix()}?mode=ro", uri=True)
    place = {n.replace(" ", "_"): p or "" for n, p in db.execute("select INVESTIGATOR_NUM, PROVENANCE from khipu_main") if n}
    raw = {k: g for k, g in turned.load()[0].items() if k not in KNOWN}
    family, best = lambda k: min(next((f for f in FAMILIES if k in f), {k})), {}
    for k in sorted(raw, key=lambda k: (-sum(map(len, raw[k])), k)):
        best.setdefault(family(k), k)
    return {k: (lengths(raw[k]), "pachacamac" in place.get(k, "").lower()) for k in sorted(best.values())}


def excess(have):
    """How far 7 stands above the middle of 6 and 8, as a ratio; have = [set of lengths]."""
    n = {x: sum(x in h for h in have)+.5 for x in (6, 7, 8)}
    return log(n[7])-(log(n[6])+log(n[8]))/2


def peak(have, seed=1, draws=DRAWS):
    """Ratio and one-sided p from khipus drawn again with replacement."""
    use = [h & {6, 7, 8} for h in have if h & {6, 7, 8}]
    rng = random.Random(seed)
    low = sum(excess(rng.choices(use, k=len(use))) <= 0 for _ in range(draws))
    return excess(use), (1+low)/(1+draws)


def site(data, kind):
    """Among khipus with a list of 5 to 9: do those from Pachacamac have a seven more often? One-sided Fisher."""
    near = [(h[kind], p) for h, p in data.values() if h[kind] & {5, 6, 7, 8, 9}]
    a, n = sum(7 in h for h, p in near if p), sum(p for _, p in near)
    k, m = sum(7 in h for h, _ in near), len(near)
    return a, n, k-a, m-n, sum(comb(k, i)*comb(m-k, n-i) for i in range(a, min(k, n)+1))/comb(m, n)


def outline():
    data = load()
    print(len(data), "khipus,", sum(p for _, p in data.values()), "from Pachacamac; khipus with a list of 5 to 9:",
          {k: (sum(bool(h[k] & {5, 6, 7, 8, 9}) for h, _ in data.values()), sum(bool(h[k] & {5, 6, 7, 8, 9}) for h, p in data.values() if p)) for k in KINDS})


def power():
    """Lists of 6, 7 and 8 made equally common on average, then some lists of 6 or 8 turned into 7."""
    data, rng = load(), random.Random(2)
    for kind in KINDS:
        use = [h[kind] & {6, 7, 8} for h, _ in data.values() if h[kind] & {6, 7, 8}]
        line = []
        for share in (0, .1, .2, .3):
            found = 0
            for t in range(60):
                fake = [{rng.choice((6, 7, 8)) for _ in h} for h in use]
                fake = [{7} if rng.random() < share else h for h in fake]
                found += peak(fake, t, 300)[1] < .0125
            line.append(f"{share:.0%}: {found}/60")
        print(f"{kind} ({len(use)} khipus with a 6, 7 or 8), turned into sevens:", ", ".join(line))


def test():
    data = load()
    for kind in KINDS:
        have = [h[kind] for h, _ in data.values()]
        r, p = peak(have)
        print(f"{kind}: khipus with a list of", {n: sum(n in h for h in have) for n in range(3, 13)})
        print(f"   seven against six and eight: {2.718281828**r:.2f} times, p {p:.4f}")
        a, n, b, m, q = site(data, kind)
        print(f"   Pachacamac: {a} of {n} have a seven, elsewhere {b} of {m}, p {q:.4f}")


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test}[stage]()
