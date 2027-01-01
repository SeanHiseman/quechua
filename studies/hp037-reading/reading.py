"""HP037 from end to end. Run: python studies/hp037-reading/reading.py read|groups|others"""
import csv
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "ur190-sections", "shared-blocks")]
import turned
from blocks import KNOTTED
from lists import FAMILIES

BASES = (100, 200, 500, 1000)
PAIRS = {b: (b*4//3, b*4//3+1) for b in BASES}                  # 133 134, 266 267, 666 667, 1333 1334
DRAWS = 20000


def cords():
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        rows = [r for r in csv.DictReader(f) if r["kfg_id"] == "HP037"]
    main = [(r["cuerda"], int(r["grupo"]), int(float(r["valor"])), r["color"], r["terminacion"] == "B") for r in rows if r["nivel"] == "0"]
    return main, {r["padre"]: (int(float(r["valor"])), r["color"]) for r in rows if r["nivel"] != "0"}


def base(v):
    """The round number that v is with a third added, and what is left over."""
    for left in (0, 100):
        for b in BASES:
            if v-left in PAIRS[b]:
                return b, left
    return None


def read():
    main, side = cords()
    for name, g, v, colour, broken in main:
        b = base(v)
        note = f"{b[0]} and a third{' + 100' if b[1] else ''}" if b else ""
        print(f"  group {g+1} {name:4} {v:5}{'~' if broken else ' '} {colour:32} {note:28} {'side cord %d %s' % side[name] if name in side else ''}")
    tally = Counter(base(v)[0] for _, _, v, *_ in main if base(v))
    print("with a third:", dict(sorted(tally.items())), "sum of the numbers", sum(v-base(v)[1] for _, _, v, *_ in main if base(v)), "of the round ones", sum(b*n for b, n in tally.items()), "| plain:", [v for _, _, v, *_ in main if not base(v)])


def groups():
    """Do cords of one colour, or neighbours in a group, make full hundreds more often than when the numbers are exchanged?"""
    main, _ = cords()
    big = [m for m in main if m[2] >= 100 and not m[4]]
    rng = random.Random(1)

    def colour(numbers):
        by = defaultdict(list)
        for m, v in zip(big, numbers):
            by[m[3]].append(v)
        return [(c, x) for c, x in by.items() if len(x) > 1 and sum(x) % 100 == 0]

    def near(numbers):
        out = []
        for i in range(len(big)):
            for n in (2, 3):
                if i+n <= len(big) and big[i][1] == big[i+n-1][1] and any(v % 100 for v in numbers[i:i+n]) and sum(numbers[i:i+n]) % 100 == 0:
                    out.append((big[i][0], numbers[i:i+n]))
        return out

    values = [m[2] for m in big]
    for name, f in (("one colour", colour), ("two or three neighbours", near)):
        real, luck = f(values), [len(f(rng.sample(values, len(values)))) for _ in range(DRAWS)]
        print(f"{name}: {len(real)} full hundreds {real}, exchanged {sum(luck)/DRAWS:.1f}, p {(1+sum(x >= len(real) for x in luck))/(DRAWS+1):.3f}")


def corpus():
    """{khipu: set of numbers of 100 or more on whole cords}, one khipu per family, HP037 left out."""
    have = defaultdict(set)
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            k = r["kfg_id"] or r["kh_id"]
            if k != "HP037" and k not in KNOTTED and r["valor"] and r["terminacion"] != "B" and float(r["valor"]) >= 100:
                have[k].add(int(float(r["valor"])))
    family, best = lambda k: min(next((f for f in FAMILIES if k in f), {k})), {}
    for k in sorted(have, key=lambda k: (-len(have[k]), k)):
        best.setdefault(family(k), k)
    return {k: have[k] for k in best.values()}


def others():
    """Are the four pairs on more khipus than other neighbouring pairs of numbers close to them?"""
    have, rng = corpus(), random.Random(2)
    count = lambda pair: sum(bool(h & set(pair)) for h in have.values())
    real, choice = {}, {}
    for b, p in PAIRS.items():
        real[b] = count(p)
        reach = max(12, b//20)
        choice[b] = [count((x, x+1)) for x in range(p[0]-reach, p[1]+reach) if x % 10 and (x+1) % 10 and not {x, x+1} & set(p)]
    print(len(have), "khipus with numbers of 100 or more; with 133/134, 266/267, 666/667, 1333/1334:", real, "| pairs close by, on average:", {b: round(sum(c)/len(c), 1) for b, c in choice.items()})
    luck = [sum(rng.choice(c) for c in choice.values()) for _ in range(DRAWS)]
    print(f"together {sum(real.values())}, by luck {sum(luck)/DRAWS:.1f}, p {(1+sum(x >= sum(real.values()) for x in luck))/(DRAWS+1):.4f}")
    many = {k: sorted(h & {x for p in PAIRS.values() for x in p}) for k, h in have.items()}
    print("khipus with two or more of the four:", {k: v for k, v in many.items() if sum(bool(set(v) & set(p)) for p in PAIRS.values()) > 1})


# >>> Added after the results
def knots():
    """Knot direction on the main cords, and khipus where it changes just once (whole cords with tens knots, five or more each way)."""
    import sqlite3
    from itertools import groupby
    from math import comb
    db = sqlite3.connect(f"file:{(turned.DATA / 'khipu.db').as_posix()}?mode=ro", uri=True)
    cord = defaultdict(lambda: defaultdict(set))
    for k, g, i, c, way in db.execute("select m.INVESTIGATOR_NUM, g.ORDINAL, c.CLUSTER_ORDINAL, c.CORD_ID, x.DIRECTION from knot x join cord c on c.CORD_ID=x.CORD_ID "
                                      "join khipu_main m on m.KHIPU_ID=c.KHIPU_ID join cord_cluster g on g.CLUSTER_ID=c.CLUSTER_ID where c.CORD_LEVEL=1 and x.TYPE_CODE='S' "
                                      "order by m.INVESTIGATOR_NUM, g.ORDINAL, c.CLUSTER_ORDINAL"):
        cord[k][g, i, c].add(way)
    both, once = 0, []
    for k, cs in cord.items():
        s = [(key[0], min(w)) for key, w in cs.items() if len(w) == 1 and w <= {"S", "Z"}]
        if min(sum(w == x for _, w in s) for x in "SZ") >= 5:
            both += 1
            runs = [(w, len(list(r))) for w, r in groupby(w for _, w in s)]
            if len(runs) == 2:
                n = runs[0][1]
                once.append((k, runs, "inside a group" if s[n-1][0] == s[n][0] else "between groups"))
    print(f"{both} khipus have five or more cords of each direction; on {len(once)} it changes just once:", *once, sep="\n  ")
    values = [m[2] for m in cords()[0]]
    print("HP037: 134 on cords", [i+1 for i, v in enumerate(values) if v == 134], f"of {len(values)}; both on the first cord of a part by luck 1 in {comb(len(values), 2)}")
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["read"]:
        {"read": read, "groups": groups, "others": others, "knots": knots}[stage]()
