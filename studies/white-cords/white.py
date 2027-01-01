"""Why do white main cords carry larger numbers? Run: python studies/white-cords/white.py count|power|test ..."""
import csv
import random
import re
import sys
from collections import Counter, defaultdict
from math import erfc, sqrt
from pathlib import Path

STAGES = sys.argv[1:] or ["count", "power", "test"]             # read before the import below, which adds its own
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "account-roles"))
sys.dont_write_bytecode = True
from account_roles import FAMILIES, MASTER                      # copies of one khipu, and the master table

SEED = 2026


def load():
    """khipu -> groups of main cords in order: (white?, lightness, number or None if knotless or not intact)."""
    found = defaultdict(list)
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["tipo"] == "p" and r["nivel"] == "0" and r["grupo"]:
                colour = re.sub(r"\([^)]*\)", "", r["color"])
                v = float(r["valor"] or 0) if r["nudos"] and r["terminacion"] == "K" and colour else 0
                found[r["kfg_id"] or r["kh_id"], r["grupo"]].append((colour == "W", float(r["lab_L"] or 0), v or None))
    khipus = defaultdict(list)
    for (k, _), g in found.items():
        khipus[k].append(g)
    for f in FAMILIES:
        for k in sorted(f & set(khipus), key=lambda k: (-len(khipus[k]), k))[1:]:
            del khipus[k]
    return khipus


def ranks(values):
    return [(sum(x < v for x in values) + (values.count(v)-1)/2) / (len(values)-1) for v in values]


def total(g, j):
    """Is cord j the sum of all other cords of the group, or of all before it, or of all after it?"""
    v = [x or 0 for *_, x in g]
    parts = [v[:j]+v[j+1:], v[:j], v[j+1:]]
    return any(sum(map(bool, p)) > 1 and sum(p) == v[j] for p in parts)


def neighbours(khipus, skip_first=False, skip_totals=False):
    """khipu -> sets of (white?, rank of the number) for the numbered cords of one group."""
    out = defaultdict(list)
    for k, groups in khipus.items():
        for g in groups:
            use = [(w, v) for j, (w, _, v) in enumerate(g) if v and not (skip_first and j == 0) and not (skip_totals and total(g, j))]
            if 0 < sum(w for w, _ in use) < len(use):
                out[k].append(list(zip([w for w, _ in use], ranks([v for _, v in use]))))
    return out


def same_place(khipus):
    """khipu -> sets of (white?, rank inside its group) for cords in the same place in groups of the same size."""
    out = defaultdict(list)
    for k, groups in khipus.items():
        places = defaultdict(list)
        for g in groups:
            use = [j for j, (*_, v) in enumerate(g) if v]
            if len(use) > 1:
                for j, y in zip(use, ranks([g[j][2] for j in use])):
                    places[len(g), j].append((g[j][0], y))
        out[k] = [s for s in places.values() if 0 < sum(w for w, _ in s) < len(s)]
    return {k: s for k, s in out.items() if s}


def shade(khipus):
    """khipu -> sets of (lighter half?, rank) among the cords that are not white. Cords of middling lightness are left out."""
    out = defaultdict(list)
    for k, groups in khipus.items():
        for g in groups:
            use = [(light, v) for w, light, v in g if v and not w]
            mid = sorted(light for light, _ in use)[len(use)//2] if use else 0
            pair = [(light > mid, v) for light, v in use if light != mid] if len({light for light, _ in use}) > 2 else [(light == max(use)[0], v) for light, v in use]
            if 0 < sum(w for w, _ in pair) < len(pair):
                out[k].append(list(zip([w for w, _ in pair], ranks([v for _, v in pair]))))
    return out


def whole_groups(khipus):
    """khipu -> one set of (all white?, rank of the average number) for groups that are all white or have no white."""
    out = {}
    for k, groups in khipus.items():
        use = []
        for g in groups:
            v = [x for *_, x in g if x]
            if len(g) > 1 and v and len({w for w, *_ in g}) == 1:
                use.append((g[0][0], sum(v)/len(v)))
        if 0 < sum(w for w, _ in use) < len(use):
            out[k] = [list(zip([w for w, _ in use], ranks([v for _, v in use])))]
    return out


def judge(data, rng, draws=4000):
    """Average lean, p by khipu (whole khipus turned round), p by cord (colours dealt out inside each set), khipus up and down."""
    leans, gap, spread = [], 0, 0
    for sets in data.values():
        own = []
        for s in sets:
            m, n, mean = sum(w for w, _ in s), len(s), sum(y for _, y in s)/len(s)
            mine = sum(y for w, y in s if w)
            own.append(mine/m - (n*mean-mine)/(n-m))
            gap += mine - m*mean
            spread += m*(n-m)/(n-1) * sum((y-mean)**2 for _, y in s)/n
        leans.append(sum(own)/len(own))
    live = [x for x in leans if abs(x) > 1e-9]
    real = abs(sum(live))
    p = (1+sum(abs(sum(x if rng.random() < .5 else -x for x in live)) >= real - 1e-9 for _ in range(draws)))/(draws+1)
    return sum(leans)/len(leans), p, erfc(abs(gap)/sqrt(2*spread)) if spread else 1, sum(x > 0 for x in live), sum(x < 0 for x in live)


TESTS = {"0 neighbours in the group": neighbours, "0 without first cords": lambda k: neighbours(k, True),
         "0 without first cords and totals": lambda k: neighbours(k, True, True),
         "1 same place in other groups": same_place, "2 lighter among coloured cords": shade, "3 white groups against coloured": whole_groups}


def count(khipus):
    for name, make in TESTS.items():
        d = make(khipus)
        print(f"{name}: khipus {len(d)}, sets {sum(map(len, d.values()))}, cords {sum(len(s) for x in d.values() for s in x)}")


def power(khipus):
    """Outcomes shuffled inside each set, then white cords raised by a fixed step in rank."""
    rng = random.Random(f"{SEED} power")
    for name in list(TESTS)[3:]:
        d, found = TESTS[name](khipus), {}
        for step in (0, .06, .12):
            hits = 0
            for _ in range(200):
                fake = {}
                for k, sets in d.items():
                    fake[k] = []
                    for s in sets:
                        ys = [y for _, y in s]
                        rng.shuffle(ys)
                        fake[k].append([(w, y+step*w) for (w, _), y in zip(s, ys)])
                hits += max(judge(fake, rng, 300)[1:3]) < .05/3
            found[step] = hits/200
        print(name, found)


def test(khipus):
    rng = random.Random(f"{SEED} test")
    for name, make in TESTS.items():
        d = make(khipus)
        print("%-34s lean %+.3f | p by khipu %.4f, by cord %.4f | khipus up %d, down %d" % (name, *judge(d, rng)), "of", len(d))


# >>> Added after the test run. FROZEN.sha256 is the script without this block and without its stage.

def numbered(g):
    use = [j for j, (*_, v) in enumerate(g) if v]
    return list(zip(use, ranks([g[j][2] for j in use]))) if len(use) > 1 else []


def shade_same_place(khipus):
    """As same_place, for lighter against darker cords, white left out."""
    out = defaultdict(list)
    for k, groups in khipus.items():
        places = defaultdict(list)
        for g in groups:
            for j, y in numbered(g):
                if not g[j][0]:
                    places[len(g), j].append((g[j][1], y))
        for s in places.values():
            mid = sorted(light for light, _ in s)[len(s)//2]
            pair = [(light > mid, y) for light, y in s if light != mid] if len({light for light, _ in s}) > 2 else [(light == max(s)[0], y) for light, y in s]
            if 0 < sum(w for w, _ in pair) < len(pair):
                out[k].append(pair)
    return out


def early(khipus, colours=None):
    """First half of each group against the second half, for the rank of the number; optionally only groups of a single colour or lightness."""
    out = defaultdict(list)
    for k, groups in khipus.items():
        for g in groups:
            if colours == "one" and len({(w, light) for w, light, _ in g}) > 1:
                continue
            s = [(j < len(g)/2, y) for j, y in numbered(g)]
            if 0 < sum(w for w, _ in s) < len(s):
                out[k].append(s)
    return out


def after(khipus):
    """Not planned: is the light-dark effect a matter of place too, and do groups run from large to small without any change of colour?"""
    rng = random.Random(f"{SEED} after")
    for name, d in {"lighter, same place in other groups": shade_same_place(khipus), "first half of the group": early(khipus),
                    "first half, groups of one colour": early(khipus, "one")}.items():
        print("%-36s lean %+.3f | p by khipu %.4f, by cord %.4f | khipus up %d, down %d" % (name, *judge(d, rng)), "of", len(d))
    first = [[g[0][0] for g in groups if len(g) > 1 and 0 < sum(w for w, *_ in g) < len(g)] for groups in khipus.values()]
    share = [[sum(w for w, *_ in g)/len(g) for g in groups if len(g) > 1 and 0 < sum(w for w, *_ in g) < len(g)] for groups in khipus.values()]
    print(f"white first cords in mixed groups {sum(map(sum, first))} of {sum(map(len, first))}, expected by chance {sum(map(sum, share)):.0f}")


# <<<
if __name__ == "__main__":
    data = load()
    for stage in STAGES:
        {"count": count, "power": power, "test": test, "after": after}[stage](data)
