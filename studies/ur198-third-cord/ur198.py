"""What does the third cord do on UR198? Run: python studies/ur198-third-cord/ur198.py [numbers|power|layouts|plant|colour|after|order_plant|order]"""
import random
import re
import sqlite3
import sys
from collections import Counter, defaultdict
from itertools import combinations, groupby
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "account-roles"))
sys.dont_write_bytecode = True
import account_roles as roles                                   # loader, exact test and copy families

SEED = 2026
SIXES = [list(range(p, p+6)) for p in (*range(73, 211, 6), 211, 234, 240, 246, 252)]
FOURS = [list(range(p, p+4)) for p in (*range(1, 49, 4), 52, 56, 60)]
SKIPS = [s for s in range(-8, 9) if s]


def table(k, rows):
    return [[(roles.main[k][p][0], roles.side(k, p)) for p in g] for g in rows]


# ---- Part 1. Numbers only.

def account(t, rules, skips=SKIPS):
    """Best share of exact matches over row skips. A rule adds some cords of one row and names the cord that receives them."""
    top = 0
    for s in skips:
        n = hits = 0
        for i in range(max(0, -s), len(t)-max(0, s)):
            n += 1
            for parts, to in rules:
                x, (v, side) = [t[i][j][0] for j in parts], t[i+s][to]
                hits += v is not None and None not in x and sum(x) == v + side
        top = max(top, hits/n)
    return top


RULES = {"A": [((1, 2), 1)], "B": [((3, 4), 3)], "C": [((5,), 4)]}
RULES["A, B and C"] = RULES["A"] + RULES["B"] + RULES["C"]


def beaten(t, rules, rng, draws, skips=SKIPS):
    real = account(t, rules, skips)
    return real, (1 + sum(account(rng.sample(t, len(t)), rules, skips) >= real for _ in range(draws))) / (draws+1)


def formulas(t):
    """Every sum or difference of up to two other quantities, from the same row and its neighbours, for each row."""
    out = {}
    base = {}
    for step in (-1, 0, 1):
        for j in (1, 3, 4, 5):
            base[f"c{j+1}{step:+d}"] = [t[i+step][j][0] if 0 <= i+step < len(t) else None for i in range(len(t))]
        base[f"s4{step:+d}"] = [t[i+step][3][1] or None if 0 <= i+step < len(t) else None for i in range(len(t))]
    for a in base:
        out[a] = base[a]
    for a, b in combinations(base, 2):
        for name, sign in ((f"{a} plus {b}", 1), (f"{a} minus {b}", -1)):
            out[name] = [None if None in (x, y) else abs(x + sign*y) for x, y in zip(base[a], base[b])]
    return out


def targets(third):
    return {"cord 3": [v for v, _ in third], "cord 3 with side cords": [None if v is None else v+s for v, s in third],
            "side cords of 3": [s or None for _, s in third]}


def best_formula(found, third, cache):
    """Least likely formula for the third cord, given how often it matches third cords from any row."""
    top = (0, None)
    for name, goal in targets(third).items():
        spread = Counter(v for v in goal if v)
        for label, values in found.items():
            hits = sum(1 for a, b in zip(values, goal) if a and a == b)
            if hits >= 4:
                n = sum(1 for a, b in zip(values, goal) if a and b)
                rate = sum(spread[v] for v in values if v) / (sum(map(bool, values)) * sum(spread.values()))
                key = hits, n, round(rate, 4)
                if key not in cache:
                    cache[key] = roles.tail(*key)
                top = max(top, (cache[key], f"{name} = {label}: {hits} of {n}, expected {n*rate:.1f}"), key=lambda x: x[0])
    return top


def elsewhere(rng):
    """The formula found on UR198, side cords of 3 = previous 2 + previous 6, on khipus of the same form."""
    pairs = []                                  # (khipu, sum in one row, side cords of the third cord in the next)
    for k in (*roles.PARACAS, "UR087", "UR088", "UR089", "UR090", "UR091"):
        for run in roles.runs_of(k):
            t = table(k, run)
            for x, y in zip(t, t[1:]):
                if None not in (x[1][0], x[5][0]) and y[2][1]:
                    pairs.append((k, x[1][0]+x[5][0], y[2][1]))
    real, null = sum(a == b for _, a, b in pairs), []
    for _ in range(5000):
        n = 0
        for _, g in groupby(pairs, lambda r: r[0]):
            g = list(g)
            n += sum(a == b for (_, a, _), b in zip(g, rng.sample([b for *_, b in g], len(g))))
        null.append(n)
    print(f"  the same formula on seven khipus of the same form: {real} of {len(pairs)}, expected {sum(null)/5000:.1f}, p {(1+sum(n >= real for n in null))/5001:.3f}")


def numbers():
    t, rng = table("UR198", SIXES), random.Random(f"{SEED} numbers")
    print("UR198 rows of six", len(t), "| best share of matches over skips of 1 to 8 rows either way")
    for blank in ("left out", "count as 0"):
        u = t if blank == "left out" else [[(v or 0, s) for v, s in row] for row in t]
        print("  knotless cords", blank, {name: "%.2f p %.3f" % beaten(u, r, rng, 1000) for name, r in RULES.items()})
    four = table("UR198", FOURS)
    print("UR198 rows of four", len(four), "big + second = next big + side, skips 1 to 4: %.2f p %.3f"
          % beaten(four, [((1, 2), 2)], rng, 2000, [s for s in SKIPS if abs(s) < 5]))
    found, third, cache = formulas(t), [row[2] for row in t], {}
    real = best_formula(found, third, cache)
    null = sorted(best_formula(found, rng.sample(third, len(third)), cache)[0] for _ in range(1000))
    print(f"Formulas tried {len(found)*3}. Best: {real[1]}. p {(1+sum(x >= real[0] for x in null))/1001:.3f}")
    elsewhere(rng)
    for share in (.5, .7):
        for label in ("c5+0 plus c6+0", "c5+0", "c4+0 minus c4+1"):
            hits = 0
            for _ in range(60):
                fake = [(f, s) if f and rng.random() < share else (v, s) for f, (v, s) in zip(found[label], third)]
                hits += best_formula(found, fake, cache)[0] > null[int(.95*len(null))]
            print(f"  planted 'cord 3 = {label}' in {share:.0%} of rows: found {hits/60:.2f}")


def planted(t, shares, rng):
    """UR198's own rows, made to follow the account as often as a khipu known to carry it."""
    out = [list(t[0])]
    for row in t[1:]:
        x, y = out[-1], list(row)
        for share, (parts, to) in zip(shares, RULES["A, B and C"]):
            v = [x[j][0] for j in parts]
            if y[to][0] is not None and None not in v and sum(v) > y[to][1] and rng.random() < share:
                y[to] = sum(v)-y[to][1], y[to][1]
        out.append(y)
    return out


def power_one(job):
    label, shares, i = job
    rng = random.Random(f"{SEED} {label} {i}")
    t = planted(table("UR198", SIXES), shares, rng)
    return label, beaten(t, RULES["A, B and C"], rng, 100)[1] < .05, beaten(t, RULES["A"], rng, 100)[1] < .05


def power():
    kinds = {"as exact as UR087": (14/44, 22/44, 31/44), "as exact as UR089": (9/27, 12/27, 24/27), "as exact as Paracas": (5/35, 3/35, 13/35)}
    with roles.Pool(5, start) as pool:
        out = pool.map(power_one, [(k, s, i) for k, s in kinds.items() for i in range(100)], chunksize=5)
    for k in kinds:
        mine = [r for r in out if r[0] == k]
        print(f"Planted account {k}: found {sum(r[1] for r in mine)/len(mine):.2f}, by rule A alone {sum(r[2] for r in mine)/len(mine):.2f}")


def start():
    roles.main, roles.sides, roles.group, roles.name = roles.load()


# ---- Part 2. Third cord, or the cord before the big one?

# Six-cord layouts whose colours were seen in ../account-roles.
SEEN = {(k, 6) for k in ("UR118", "UR119", "UR087", "UR088", "UR089", "UR090", "UR091", "UR092", "UR198", "AS044", "AS006", "QU014", "QU009")}


def layouts():
    """Khipus with six or more recorded groups of one size and one cord that is usually the largest, not the fourth."""
    out = []
    for k in sorted(roles.main):
        if k in ("UR118", "UR119"):
            continue
        groups = [tuple(g) for _, g in groupby(sorted(roles.main[k]), roles.group[k].get)]
        for w in range(3, 13):
            rows, top = [], Counter()
            for g in groups:
                v = [roles.main[k][p][0] or 0 for p in g]
                if len(g) == w and sum(map(bool, v)) >= 2:
                    rows.append(g)
                    if v.count(max(v)) == 1:
                        top[v.index(max(v))] += 1
            if len(rows) < 6 or not top or (k, w) in SEEN:
                continue
            big, times = top.most_common(1)[0]
            if times >= .6*len(rows) and big not in (0, 3):
                out.append((k, w, big, rows))
    return out


def compared():
    """Cords with side cords in the slot before the big cord ("slot") and in third place ("third")."""
    cords = []
    assert all(len({k for k, *_ in layouts()} & f) < 2 for f in roles.FAMILIES), "two copies of one khipu"
    for k, w, big, rows in layouts():
        for g in rows:
            for j, place in ((big-1, 0), (2, 1)):
                if roles.sides[k, g[j]]:
                    cords.append(((k, g[j]), place, len(roles.sides[k, g[j]])))
    return cords


def show_layouts():
    cords = compared()
    print("Layouts whose big cord is not first or fourth: cords with side cords in the slot before it, and in third place")
    for k, w, big, rows in layouts():
        n = [sum(c[0][0] == k and c[1] == place for c in cords) for place in (0, 1)]
        print(f"  {k:7} width {w:2} rows {len(rows):2} big cord {big+1} | slot (cord {big}) {n[0]}, third {n[1]}")


def half(cs):
    return any(c in ("W:AB", "W:MB") for *_, c in cs)


def white(cs):
    """A side cord that mixes white with another colour, whatever the recorder called it."""
    return any("W" in (parts := re.split("[:-]", segment)) and len(set(parts)) > 1
               for *_, c in cs if c for segment in re.sub(r"\([^)]*\)", "", c).split("/"))


def verdict(cords, marked):
    return roles.contrast(cords, marked, 0, 1), roles.contrast(cords, marked, 1, 0)


def plant():
    cords, rng = compared(), random.Random(f"{SEED} plant")
    for label, pool in (("UR198 rows of four", [c for c in cords if c[0][0] == "UR198"]), ("other khipus", [c for c in cords if c[0][0] != "UR198"])):
        for where in (0, 1):
            for strong, weak in ((.53, .04), (.53, .2)):
                found = Counter()
                for _ in range(1000):
                    marked = {key for key, place, n in pool if rng.random() < (strong if place == where else weak)}
                    slot, third = verdict(pool, marked)
                    found["slot"] += slot < .05
                    found["third"] += third < .05
                print(f"{label}: sign really on the {('slot', 'third cord')[where]}, {strong} against {weak}: says", {a: found[a]/1000 for a in ("slot", "third")})


def colour():
    cords = compared()
    for sign, test in (("W:AB or W:MB", half), ("white mixed with anything", white)):
        marked = {key for key, *_ in cords if test(roles.sides[key])}
        print("\nSign:", sign)
        for label, pool in (("UR198 rows of four", [c for c in cords if c[0][0] == "UR198"]), ("other khipus", [c for c in cords if c[0][0] != "UR198"])):
            count = [f"{sum(c[0] in marked for c in pool if c[1] == place)} of {sum(c[1] == place for c in pool)}" for place in (0, 1)]
            print(f"  {label}: slot {count[0]}, third {count[1]} | p slot above third %.4f, third above slot %.4f" % verdict(pool, marked))
            both = {c[0][0] for c in pool if c[1] == 0} & {c[0][0] for c in pool if c[1] == 1}
            print("    marked cords on khipus with side cords in both places:", len({c[0] for c in pool if c[0][0] in both} & marked))
            if len(both) > 1:
                left = [verdict([c for c in pool if c[0][0] != k], marked) for k in sorted(both)]
                print("    worst p with one khipu left out: slot %.4f, third %.4f" % tuple(map(max, zip(*left))))
        for k in sorted({c[0][0] for c in cords}):
            mine = [c for c in cords if c[0][0] == k]
            count = [(sum(c[0] in marked for c in mine if c[1] == place), sum(c[1] == place for c in mine)) for place in (0, 1)]
            if count[0][0] or count[1][0]:
                print(f"    {k:7} slot {count[0][0]} of {count[0][1]}, third {count[1][0]} of {count[1][1]}")


# >>> Added after the colour run. FROZEN.sha256 is the script without this block and without its three stages.

def after():
    """Not planned: marked against unmarked third cords in UR198's rows of six."""
    rng, rows = random.Random(f"{SEED} after"), [g for g in SIXES if roles.sides["UR198", g[2]]]
    marks = [half(roles.sides["UR198", g[2]]) for g in rows]
    value = lambda p: roles.main["UR198"][p][0] or 0
    facts = {"third cord": lambda g: value(g[2]), "its side cords, number": lambda g: len(roles.sides["UR198", g[2]]),
             "its side cords, sum": lambda g: roles.side("UR198", g[2]), "big cord": lambda g: value(g[3]),
             "fifth and sixth cord": lambda g: value(g[4])+value(g[5]), "place on the khipu": lambda g: g[0]}
    print("\nMarked third cords", sum(marks), "of", len(marks), "| average when marked, unmarked, p")
    for name, f in facts.items():
        x = [f(g) for g in rows]
        gap = lambda m: abs(sum(v for v, y in zip(x, m) if y)/sum(m) - sum(v for v, y in zip(x, m) if not y)/(len(m)-sum(m)))
        p = (1+sum(gap(rng.sample(marks, len(marks))) >= gap(marks) - 1e-9 for _ in range(5000)))/5001
        print("  %-23s %.1f %.1f p %.2f" % (name, sum(v for v, y in zip(x, marks) if y)/sum(marks), sum(v for v, y in zip(x, marks) if not y)/(len(marks)-sum(marks)), p))


def out_of_order():
    """Khipus whose side cords were not recorded from the top of the cord down in at least 90% of the cords that can be checked."""
    db = sqlite3.connect((roles.MASTER.parent / "khipu.db").resolve().as_uri() + "?mode=ro", uri=True)
    cords, good = defaultdict(list), defaultdict(list)
    for k, parent, place in db.execute("select okr_num, pendant_from, attach_pos from cord join khipu_main using (khipu_id) "
                                       "where cord_level = 2 and attach_pos <> '' order by cord_ordinal"):
        cords[k, parent].append(float(place))
    for (k, _), places in cords.items():
        if len(set(places)) > 1:
            good[k].append(places == sorted(places))
    return {k for k, g in good.items() if sum(g) < .9*len(g)}


def strings(test):
    """khipu -> marks in order of attachment, for cords with marked and unmarked side cords. UR198 apart, one khipu per copy family."""
    out, bad = defaultdict(list), out_of_order()
    for (k, _), cs in sorted(roles.sides.items()):
        m = [test([c]) for c in cs]
        if any(m) and not all(m) and roles.name[k] not in bad:
            out[k].append(m)
    for f in roles.FAMILIES:
        for k in sorted(f & set(out), key=lambda k: (-len(out[k]), k))[1:]:
            del out[k]
    return out.pop("UR198"), out


def order_test(cords, rng, draws=2000):
    """p that the last side cord is marked more often than the first (whole khipus turned round), and than chance (marks dealt out inside each cord)."""
    lean = [sum(m[-1]-m[0] for m in ms)/len(ms) for ms in cords.values()]
    real = sum(lean)
    p = (1+sum(sum(rng.choice((x, -x)) for x in lean) >= real - 1e-9 for _ in range(draws)))/(draws+1)
    return p, roles.exceed([(m[-1], 1, sum(m[:-1]), len(m)-1) for ms in cords.values() for m in ms])


def order_plant():
    rng, (_, cords) = random.Random(f"{SEED} order"), strings(half)
    print("\nOther khipus with marked and unmarked side cords on one cord", len(cords), "| cords", sum(map(len, cords.values())), "| most on one khipu", max(map(len, cords.values())))
    for share in (0, .3, .6):
        found = 0
        for _ in range(200):
            fake = {}
            for k, ms in cords.items():
                fake[k] = [rng.sample(m, len(m)) for m in ms]
                for m in fake[k]:
                    if not m[-1] and rng.random() < share:
                        i = rng.choice([i for i, x in enumerate(m) if x])
                        m[i], m[-1] = m[-1], m[i]
            found += max(order_test(fake, rng, 300)) < .05
        print(f"  sign moved to the end in {share:.0%} of cords: found {found/200:.2f}")


def order():
    rng = random.Random(f"{SEED} order test")
    for sign, test in (("W:AB or W:MB", half), ("white mixed with anything", white)):
        own, cords = strings(test)
        print("\nSign:", sign, "| UR198 (seen first): last %d of %d, expected %.1f" % (sum(m[-1] for m in own), len(own), sum(sum(m)/len(m) for m in own)))
        every = [m for ms in cords.values() for m in ms]
        print("  other khipus %d, cords %d: last marked %d, first marked %d, expected %.1f" % (len(cords), len(every), sum(m[-1] for m in every), sum(m[0] for m in every), sum(sum(m)/len(m) for m in every)))
        print("  p last above first, by khipu %.4f | last above chance, by cord %.4f" % order_test(cords, rng, 20000))
        turned = {k: [m[::-1] for m in ms] for k, ms in cords.items()}
        print("  p first above last, by khipu %.4f | first above chance, by cord %.4f" % order_test(turned, rng, 20000))
        lean = Counter((x > 0)-(x < 0) for x in (sum(m[-1]-m[0] for m in ms) for ms in cords.values()))
        print("  khipus leaning to the last", lean[1], "to the first", lean[-1], "even", lean[0])


# <<<
STAGES = {"numbers": numbers, "power": power, "layouts": show_layouts, "plant": plant, "colour": colour, "after": after, "order_plant": order_plant, "order": order}
if __name__ == "__main__":
    chosen = sys.argv[1:] or list(STAGES)
    roles.main, roles.sides, roles.group, roles.name = roles.load(colour=bool({"colour", "after", "order_plant", "order"} & set(chosen)))
    for stage in chosen:
        STAGES[stage]()
