"""Do knot heights change where the Aschers end a part? Run: python studies/ascher-parts/ends.py outline|power|test"""
import json
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists", "knot-direction", "knot-height")]
from direction import score
from height import load

# Main cords up to the end of each part, read from the Aschers' notes and our group sizes before any height was compared. (44, 45): cord 45 is a marker.
ENDS = {
    "UR1032": [(57, 58), (130, 131), (203, 204), (276, 277), (341, 342)], "UR1034": [34, 103], "AS050": [59, 186], "AS074": [7, (52, 53)], "AS077": [20],
    "AS079": [(54, 55), (67, 68)], "UR1084": [(186, 187)], "UR1088": [2, 51, 82], "UR1113": [(44, 45), (105, 106), 161], "AS133": [(12, 13), (41, 42)],
    "UR1136": [(90, 91)], "UR1140": [90], "UR1143": [22], "UR1144": [(16, 17), (37, 38), 58], "UR1145": [2, 30], "UR1146": [(72, 73), (85, 86)],
    "UR1148": [4, 12], "UR1166": [(111, 112)], "AS170": [8, (57, 58)], "UR1175": [104, 119], "UR1179": [15], "AS200": [18],
    "AS207A": [(1, 2), 77, 149], "AS212": [10, 31, 39, 64]}
SEEN = {"AS050", "UR1084", "UR1088", "UR1144", "UR1175", "AS207A"}                     # their cuts were printed in the knot-height study
NEAR, SIDE, DRAWS = 2, 15, 4000


def spans(k):
    return [e if isinstance(e, tuple) else (e, e) for e in ENDS[k]]


def change(cords, at, colour=True):
    """Size of the height change at a border: rank-sum z between the 15 knotted cords before and after, numbers with as many digits (and cords of one colour)."""
    sides = [defaultdict(list), defaultdict(list)]
    for s, part in zip(sides, ([c for c in cords[:at] if c[3]][-SIDE:], [c for c in cords[at:] if c[3]][:SIDE])):
        for c in part:
            for q, h in c[3].items():
                s[c[1] if colour else "", c[4], q].append(h)
    won = var = 0
    for s in sides[0]:
        a, b = sides[0][s], sides[1].get(s, [])
        won += sum((y > x)-(y < x) for x in a for y in b)
        var += len(a)*len(b)*(len(a)+len(b)+1)/3
    return abs(won)/var**.5 if var >= 10 else None


def borders(k, groups, ends, colour=True):
    """[(size of the change, is a part end)] for all borders between groups; the borders around a marker count once."""
    cords, rows, at = [c for g in groups for c in g], [], 0
    for g in groups[:-1]:
        at += len(g)
        end = any(a <= at <= b for a, b in ends)
        if not any(a < at <= b for a, b in ends):
            x = change(cords, at, colour)
            if x is not None:
                rows.append((x, end))
    return rows


def ranked(rows):
    order = sorted(x for x, _ in rows)
    return [([(order.index(x)+(order.count(x)-1)/2)/len(rows) for x, _ in rows], [e for _, e in rows])]


def usable(rows):
    return len(rows) >= 4 and 0 < sum(e for _, e in rows) < len(rows) and len({x for x, _ in rows}) > 1


def outline():
    data, cuts = load(), json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))
    for k in ENDS:
        edge, n = set(), 0
        for g in data[k]:
            n += len(g)
            edge.add(n)
        assert all(b in edge for _, b in spans(k)) or k == "UR1166" or k == "AS200", k
    for colour in (True, False):
        rows = [r for r in (borders(k, data[k], spans(k), colour) for k in ENDS) if usable(r)]
        print(f"test 1{'' if colour else ', colours mixed'}: {len(rows)} khipus, {sum(e for r in rows for _, e in r)} part ends among {sum(map(len, rows))} borders")
    print("test 2:", len([k for k in ENDS if k in cuts and k not in SEEN]), "khipus with a cut that nobody has seen")


def plant(a):
    """Random borders become part ends, and every second part gets its knots so many centimetres lower."""
    data, shift, seed = a
    rng, khipus = random.Random(seed), {}
    for k, groups in data.items():
        edge, n = [], 0
        for g in groups[:-1]:
            n += len(g)
            edge.append(n)
        ends = sorted(rng.sample(edge, min(len(ENDS[k]), len(edge))))
        moved, at = [], 0
        for g in groups:
            s = shift*(sum(e <= at for e in ends) % 2)
            moved.append([c[:3]+({q: h+s for q, h in c[3].items()}, c[4]) for c in g])
            at += len(g)
        rows = borders(k, moved, [(e, e) for e in ends])
        if usable(rows):
            khipus[k] = ranked(rows)
    return shift, score(khipus, rng, 400)[1] < .025


def power():
    data, got = {k: g for k, g in load().items() if k in ENDS}, defaultdict(list)
    with Pool(6) as pool:
        for s, ok in pool.imap_unordered(plant, [(data, s, i) for s in (0, 1, 2, 3) for i in range(60)], 4):
            got[s].append(ok)
    print("test 1, every second part moved by", ", ".join(f"{s} cm: found in {sum(v)} of {len(v)}" for s, v in sorted(got.items())))


def hits(names, cuts, data, show):
    """Cuts within two cords of a part end, and how often that many hits come by luck."""
    luck, real = [1.0], 0
    for k in names:
        n, cut = sum(map(len, data[k])), cuts[k]["cut"]
        close = lambda x: any(a-NEAR <= x <= b+NEAR for a, b in spans(k))
        q = sum(close(x) for x in range(1, n))/(n-1)
        luck = [a*(1-q)+b*q for a, b in zip(luck+[0], [0]+luck)]
        real += close(cut)
        if show:
            print(f"   {k}: cut {cut} of {n} (p {cuts[k]['p']:.3f}), parts end at {ENDS[k]}{' HIT' if close(cut) else ''}; by luck {q:.0%}")
    return real, sum(i*x for i, x in enumerate(luck)), sum(luck[real:])


def test():
    data, cuts = load(), json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))
    for colour in (True, False):
        khipus = {k: ranked(r) for k in ENDS if usable(r := borders(k, data[k], spans(k), colour))}
        z, p, each = score(khipus, random.Random(1), DRAWS)
        at = [r for v in khipus.values() for ranks, e in v for r, x in zip(ranks, e) if x]
        order = sorted(each, key=lambda k: each[k][1])
        less = score({k: khipus[k] for k in order[3:]}, random.Random(1), DRAWS)[1]
        print(f"test 1{'' if colour else ', colours mixed (not counted)'}: {len(khipus)} khipus, {len(at)} part ends, average rank {sum(at)/len(at):.0%}, z {z:.2f}, p {p:.4f}; without the strongest three p {less:.3f}; strongest",
              ", ".join(f"{k} {each[k][1]:.3f} ({each[k][2]} of {each[k][3]})" for k in order[:6]))
    fresh = [k for k in ENDS if k in cuts and k not in SEEN]
    print("test 2: {} hits, by luck {:.1f}, p {:.4f}".format(*hits(fresh, cuts, data, True)))
    print("   with the cuts seen before: {} hits, by luck {:.1f}, p {:.4f}".format(*hits([k for k in ENDS if k in cuts], cuts, data, False)))


# >>> Added after the results
# the khipus left out of the blind test, so that every clear cut is counted
EARLIER = {"UR1109": [48, 103, 153, 203, 228, 261], "UR1149": [10, 68], "UR1152": [9, 24, 44, 56], "AS044": [42, 57], "UR1126": [(65, 66), 97]}


def after():
    """Clear cuts (p < 0.05) and unclear ones apart."""
    data, cuts = load(), json.loads((HERE / "cuts.json").read_text(encoding="utf-8"))
    ENDS.update(EARLIER)
    use = [k for k in ENDS if k in cuts]
    for name, names in (("clear cuts", [k for k in use if cuts[k]["p"] < .05]), ("clear cuts, without UR1109 and UR1149, which raised the question", [k for k in use if cuts[k]["p"] < .05 and k not in ("UR1109", "UR1149")]),
                        ("clear cuts, blind only", [k for k in use if cuts[k]["p"] < .05 and k not in EARLIER and k not in SEEN]),
                        ("unclear cuts", [k for k in use if cuts[k]["p"] >= .05])):
        print("{}: {} khipus, {} hits, by luck {:.1f}, p {:.4f}".format(name, len(names), *hits(names, cuts, data, name == "clear cuts")))
# <<<


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "after": after}[stage]()
