"""Do the accounts fall short where a side cord has snapped off? Run: python studies/lost-side-cords/shortfall.py count|power|test ..."""
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

STAGES = sys.argv[1:] or ["count", "power", "test"]             # read before the import below, which adds its own
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "account-roles"))
sys.dont_write_bytecode = True
import account_roles as roles                                   # loader, rows of six and exact stratified test

SEED = 2026
GROUPS = {"Paracas": ("UR118", "UR119"), "Santa": ("UR087", "UR088", "UR089", "UR090", "UR091")}
RULES = {"A": ((1, 2), 1), "B": ((3, 4), 3), "C": ((5,), 4)}     # cords added in one row, cord that receives them in the next


def links(k, rng=None):
    """Usable links: (khipu, rule, receiving cord, sent, received with its recorded side cords). With rng, the sending row is a random one."""
    out, skip = [], 4 if k == "UR087" else 1
    every = [g for run in roles.rows_of(k) for g in run]
    for run in roles.rows_of(k):
        for x, y in zip(run, run[skip:]):
            for rule, (parts, to) in RULES.items():
                source = rng.choice(every) if rng else x
                cords = [roles.main[k][source[j]] for j in parts] + [roles.main[k][y[to]]]
                if all(v and not broken for v, broken in cords):
                    out.append((k, rule, y[to], sum(v for v, _ in cords[:-1]), cords[-1][0] + roles.side(k, y[to])))
    return out


def lost(k, p):
    """Has the cord a side cord that is broken off?"""
    return any(broken for _, broken, _ in roles.sides[k, p])


def near(sent, got):
    return abs(sent-got) <= max(3, .1*sent)


def compare(rows, by_side_cords=False):
    """Exact p that near misses fall short more often on receiving cords with a lost side cord. rows: (link, shortfall, lost?)."""
    strata = defaultdict(lambda: [0, 0, 0, 0])
    for (k, rule, p, *_), short, gone in rows:
        cell = strata[k, rule, min(3, len(roles.sides[k, p])) if by_side_cords else 0]
        cell[0 if gone else 2] += short > 0
        cell[1 if gone else 3] += 1
    return roles.exceed([t for t in strata.values() if t[1] and t[3]])


def usable(khipus):
    return [(link, link[3]-link[4], lost(link[0], link[2])) for k in khipus for link in links(k)]


def count():
    for name, khipus in GROUPS.items():
        rows = usable(khipus)
        print(name, "links", len(rows), "with a lost side cord", sum(gone for *_, gone in rows), Counter((l[0], l[1]) for l, _, gone in rows if gone))


def power():
    """A share of links is real: exact, or short by a side cord's number if one is lost. The rest come from random rows."""
    rng = random.Random(f"{SEED} power")
    for name, khipus in GROUPS.items():
        rows = usable(khipus)
        numbers = {k: [v for (kk, p), cs in roles.sides.items() if kk == k for v, broken, _ in cs if v and not broken] for k in khipus}
        noise = {k: [l for _ in range(20) for l in links(k, rng)] for k in khipus}
        for share in (0, .3, .5):
            hits = 0
            for _ in range(400):
                fake = []
                for link, _, gone in rows:
                    other = rng.choice(noise[link[0]])
                    miss = (rng.choice(numbers[link[0]]) if gone else 0) if rng.random() < share else other[3]-other[4]
                    if abs(miss) <= max(3, .1*link[3]):
                        fake.append((link, miss, gone))
                hits += compare(fake) < .05
            print(f"{name}: account real in {share:.0%} of links, found {hits/400:.2f}")


def show(label, rows):
    print(f"\n{label}")
    for gone in (True, False):
        mine = [s for _, s, g in rows if g == gone]
        print(f"  side cord {'lost ' if gone else 'whole'}: short {sum(s > 0 for s in mine)}, exact {sum(s == 0 for s in mine)}, over {sum(s < 0 for s in mine)}")
    print("  p %.4f | among cords with equal numbers of side cords %.4f" % (compare(rows), compare(rows, True)))


def test():
    for name, khipus in GROUPS.items():
        rows = usable(khipus)
        show(f"{name}, near links (within 3 or 10%)", [r for r in rows if near(*r[0][3:])])
        show(f"{name}, all links", rows)
        for link, short, gone in rows:
            if near(*link[3:]) and (gone or short):
                k, rule, p, sent, got = link
                print(f"    {k} {rule} p{p}: sent {sent}, received {got}, short {short:+d}", "| lost" if gone else "| whole", [c for _, broken, c in roles.sides[k, p] if broken])


# >>> Added after the test run. FROZEN.sha256 is the script without this block and without its stage.

def after():
    """Not planned: dark brown cords only, the direction of misses alone, and what random rows would give."""
    rng = random.Random(f"{SEED} after")
    dark = lambda link: any(broken and c == "KB" for _, broken, c in roles.sides[link[0], link[2]])
    print("\nDark brown side cords lost, against whole side cords")
    for name, khipus in GROUPS.items():
        rows = [r for r in usable(khipus) if near(*r[0][3:]) and (dark(r[0]) or not r[2])]
        mine = [r for r in rows if r[2]]
        print(f"  {name}: exact {sum(s == 0 for _, s, _ in mine)} of {len(mine)} near links, whole {sum(s == 0 for _, s, g in rows if not g)} of {len(rows)-len(mine)}",
              "| p %.4f" % compare([(l, s != 0, g) for l, s, g in rows]), "| shortfalls", sorted(s for _, s, _ in mine))
    print("Direction alone: near links that miss")
    for name, khipus in GROUPS.items():
        rows = [r for r in usable(khipus) if near(*r[0][3:]) and r[1]]
        print(f"  {name}: short with a lost cord {sum(s > 0 for _, s, g in rows if g)} of {sum(g for *_, g in rows)}, with whole cords {sum(s > 0 for _, s, g in rows if not g)} of {sum(not g for *_, g in rows)} | p %.4f" % compare(rows))
    print("Near links at a lost side cord if the sending row is a random one, average of 500")
    for name, khipus in GROUPS.items():
        found = sum(near(*l[3:]) for _ in range(500) for k in khipus for l in links(k, rng) if lost(k, l[2]))/500
        print(f"  {name}: {found:.1f}, observed {sum(near(*l[3:]) and g for l, _, g in usable(khipus))}")


# <<<
if __name__ == "__main__":
    roles.main, roles.sides, roles.group, roles.name = roles.load(colour=True)
    for stage in STAGES:
        {"count": count, "power": power, "test": test, "after": after}[stage]()
