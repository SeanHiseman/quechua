"""Does a cord's colour say anything about its own number? Run: python studies/side-cord-numbers/numbers.py count|power|test ..."""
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
SIGN = "W with AB or MB"
KNOWN = {"KB": {"UR118", "UR119"}, SIGN: {"UR198"}}             # khipus where the answer was seen beforehand


def clean(colour):
    """Colour code without cord stretches. Mottled and twisted codes do not depend on the order of the names."""
    c = re.sub(r"\([^)]*\)", "", colour)
    for mark in ":-":
        if mark in c and not set("/:-") - {mark} & set(c):
            c = mark.join(sorted(c.split(mark)))
    return SIGN if c in ("AB:W", "MB:W") else c


def load():
    """level -> khipu -> sets of cords compared with each other: (colour, value or 0 if knotless, end of cord)."""
    sets = {"side": defaultdict(list), "main": defaultdict(list)}
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["tipo"] == "p" and r["color"] and (r["nivel"] != "0" or r["grupo"]):
                k = r["kfg_id"] or r["kh_id"]
                level, near = ("side", r["padre"]) if r["nivel"] != "0" else ("main", r["grupo"])
                sets[level][k, near].append((clean(r["color"]), float(r["valor"] or 0) if r["nudos"] else 0, r["terminacion"]))
    out = {}
    for level, found in sets.items():
        khipus = defaultdict(list)
        for (k, _), cords in found.items():
            if len(cords) > 1:
                khipus[k].append(cords)
        for f in FAMILIES:
            for k in sorted(f & set(khipus), key=lambda k: (-len(khipus[k]), k))[1:]:
                del khipus[k]
        out[level] = khipus
    return out


ENDS = {"every cord": lambda end: True, "intact end": lambda end: end == "K", "broken end": lambda end: end == "B"}


def table(khipus, colour, outcome, ends):
    """khipu -> [(this colour?, outcome)] for sets holding the colour and another. Outcome: knotless, or rank among knotted cords."""
    out = defaultdict(list)
    for k, sets in khipus.items():
        if k in KNOWN.get(colour, ()):
            continue
        for cords in sets:
            use = [(c == colour, v) for c, v, end in cords if ENDS[ends](end) and (outcome == "blank" or v > 0)]
            if 0 < sum(c for c, _ in use) < len(use):
                values = [v for _, v in use]
                rank = lambda v: (sum(x < v for x in values) + (values.count(v)-1)/2) / (len(values)-1)
                out[k].append([(c, float(v == 0) if outcome == "blank" else rank(v)) for c, v in use])
    return out


def judge(data, rng, draws=4000):
    """Average lean of the colour, p by khipu (whole khipus turned round) and p by cord (colours dealt out inside each set)."""
    leans, gap, spread = [], 0, 0
    if not data:
        return 0, 1, 1, 0, 0
    for sets in data.values():
        own = []
        for s in sets:
            m, n, mean = sum(c for c, _ in s), len(s), sum(y for _, y in s)/len(s)
            mine = sum(y for c, y in s if c)
            own.append(mine/m - (n*mean-mine)/(n-m))
            gap += mine - m*mean
            spread += m*(n-m)/(n-1) * sum((y-mean)**2 for _, y in s)/n
        leans.append(sum(own)/len(own))
    live = [x for x in leans if abs(x) > 1e-9]
    real = abs(sum(live))
    p = (1+sum(abs(sum(x if rng.random() < .5 else -x for x in live)) >= real - 1e-9 for _ in range(draws)))/(draws+1)
    return sum(leans)/len(leans), p, erfc(abs(gap)/sqrt(2*spread)) if spread else 1, sum(x > 0 for x in live), sum(x < 0 for x in live)


def colours(khipus, outcome):
    """Colours with enough intact cords: at least 40 sets on 10 khipus."""
    names = {c for sets in khipus.values() for cords in sets for c, *_ in cords}
    good = []
    for c in sorted(names):
        d = table(khipus, c, outcome, "intact end")
        if len(d) >= 10 and sum(map(len, d.values())) >= 40:
            good.append(c)
    return good


def count(data):
    for level, khipus in data.items():
        for outcome in ("blank", "rank"):
            print(f"\n{level} cords, {outcome}: colours with enough intact cords (khipus, sets)")
            print("  " + ", ".join(f"{c} ({len(d)}, {sum(map(len, d.values()))})" for c in colours(khipus, outcome) for d in [table(khipus, c, outcome, "intact end")]))


def power(data):
    rng = random.Random(f"{SEED} power")
    print("\nShare of planted effects found, both p < 0.025, intact ends")
    for level, colour, outcome in (("side", "KB", "blank"), ("main", "KB", "blank"), ("side", SIGN, "blank"), ("side", SIGN, "rank")):
        d, found = table(data[level], colour, outcome, "intact end"), {}
        for share in (0, .15, .3, .6):
            hits = 0
            for _ in range(200):
                fake = {}
                for k, sets in d.items():
                    fake[k] = []
                    for s in sets:
                        ys = [y for _, y in s]
                        rng.shuffle(ys)
                        fake[k].append([(c, max(ys) if c and outcome == "rank" and rng.random() < share else 1.0 if c and outcome == "blank" and rng.random() < share else y)
                                        for (c, _), y in zip(s, ys)])
                _, a, b, *_ = judge(fake, rng, 300)
                hits += max(a, b) < .025
            found[share] = hits/200
        print(f"  {level} {colour} {outcome}: {len(d)} khipus, {sum(map(len, d.values()))} sets |", found)


def test(data):
    rng = random.Random(f"{SEED} test")
    for level, khipus in data.items():
        for outcome in ("blank", "rank"):
            names = colours(khipus, outcome)
            result = {(c, e): judge(table(khipus, c, outcome, e), rng) for c in names for e in ENDS}
            order = sorted(names, key=lambda c: max(result[c, "intact end"][1:3]))
            passed = max((i for i, c in enumerate(order, 1) if max(result[c, "intact end"][1:3]) <= .05*i/len(order)), default=0)
            print(f"\n{level} cords, {'share knotless against neighbours' if outcome == 'blank' else 'rank of number among neighbours'}. Lean, p by khipu, p by cord, khipus up/down")
            for i, c in enumerate(order):
                print(f"  {c:16}" + " | ".join(f"{e} {r[0]:+.2f} {r[1]:.4f} {r[2]:.4f} {r[3]}/{r[4]}" for e in ENDS for r in [result[c, e]]), "PASS" if i < passed else "")


# >>> Added after the test run. FROZEN.sha256 is the script without this block and without its stage.

def after(_):
    """Not planned: are the blank dark brown cords short stubs, and are they blanker than other broken cords of the same length?"""
    cords = defaultdict(list)
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["tipo"] == "p" and r["color"] and re.fullmatch(r"[\d.]+", r["largo"]):
                dark, blank = clean(r["color"]) == "KB", not r["nudos"] or float(r["valor"] or 0) == 0
                cords["main" if r["nivel"] == "0" else "side", dark, r["terminacion"]].append((float(r["largo"]), blank))
                if r["nivel"] == "1" and r["kfg_id"] in ("UR118", "UR119") and dark:
                    cords["Paracas"].append((float(r["largo"]), blank, r["terminacion"]))
    for level in ("side", "main"):
        for dark in (True, False):
            mine = sorted(cords[level, dark, "B"])
            share = lambda low, high: [b for x, b in mine if low <= x < high]
            print(f"{level} cords, broken, {'dark brown' if dark else 'other    '}: {len(mine)}, middle length {mine[len(mine)//2][0]} cm | share blank by length",
                  ", ".join(f"{low}-{high}: {sum(s)/len(s):.2f} ({len(s)})" for low, high in ((0, 5), (5, 10), (10, 20), (20, 40)) for s in [share(low, high)]))
            whole = [b for _, b in cords[level, dark, "K"]]
            print(f"    intact: {sum(whole)} of {len(whole)} blank")
    stubs = cords["Paracas"]
    print("Dark brown side cords on UR118 and UR119:", len(stubs), Counter(("blank" if b else "knots", end) for _, b, end in stubs), "at most 5.5 cm long:", sum(x <= 5.5 for x, *_ in stubs))


# <<<
if __name__ == "__main__":
    cords = load()
    for stage in STAGES:
        {"count": count, "power": power, "test": test, "after": after}[stage](cords)
