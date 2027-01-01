"""Were UR119 and UR118 one khipu? Run: python studies/paracas-join/join.py ends|luck ..."""
import sys
from math import log2
from pathlib import Path

STAGES = sys.argv[1:] or ["ends", "luck"]                       # read before the import below, which adds its own
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "account-roles"))
sys.dont_write_bytecode = True
import account_roles as roles                                   # loader and rows of six

LOOSE = tuple(range(7, 1, -1))                                  # UR118 p2 to p7, back to front


def row(k, g):
    """[(number, recorded side cords)] for the cords of a group in the order given."""
    fixed = {("UR118", 4): 192}                                 # Khipu Field Guide, 13 November 2025; the master table has 102
    return [(fixed.get((k, p), roles.main[k][p][0]) or 0, roles.side(k, p)) for p in g]


def misses(x, y):
    """Sent minus received for 2+3 -> 2, 4+5 -> 4 and 6 -> 5. None if a balance is missing."""
    if not all(x[j][0] for j in range(1, 6)) or not all(y[j][0] for j in (1, 3, 4)):
        return None
    got = [y[j][0]+y[j][1] for j in (1, 3, 4)]
    return [s-g for s, g in zip((x[1][0]+x[2][0], x[3][0]+x[4][0], x[5][0]), got)]


def bits(m):
    return sum(log2(1+abs(v)) for v in m)


def groups():
    """Rows of six on both khipus in catalogue order, without the loose group."""
    return {k: [g for run in roles.paracas_rows(k) for g in run if g[0] != 2] for k in ("UR119", "UR118")}


def ends():
    g = groups()
    loose, back, first, last = row("UR118", LOOSE), row("UR118", LOOSE[::-1]), {k: row(k, g[k][0]) for k in g}, {k: row(k, g[k][-1]) for k in g}
    options = {"UR119 end -> loose group, back to front": (last["UR119"], loose), "UR119 end -> loose group, catalogue order": (last["UR119"], back),
               "UR118 end -> loose group, back to front": (last["UR118"], loose), "UR118 end -> loose group, catalogue order": (last["UR118"], back),
               "loose group, back to front -> UR119 start": (loose, first["UR119"]), "loose group, catalogue order -> UR119 start": (back, first["UR119"]),
               "UR119 end -> UR118 first six": (last["UR119"], first["UR118"]), "UR118 end -> UR119 start": (last["UR118"], first["UR119"]),
               "loose group, back to front -> UR118 first six": (loose, first["UR118"]), "loose group, catalogue order -> UR118 first six": (back, first["UR118"])}
    print("Ways to join the ends. Misses for A, B, C and total cost in bits")
    for name, (x, y) in options.items():
        m = misses(x, y)
        print(f"  {name:52}", m, "%.1f" % bits(m) if m else "missing cords")
    return len(options), bits(misses(last["UR119"], loose))


def luck():
    tried, real = ends()
    g = groups()
    rows = [(k, i, row(k, r)) for k in g for i, r in enumerate(g[k])]
    linked = {(k, i) for k in g for i in range(len(g[k])) if i+1 < len(g[k]) and g[k][i+1][0]-g[k][i][0] == 7}
    loose = row("UR118", LOOSE)
    ranked = sorted((bits(m), k, g[k][i][0]) for k, i, x in rows for m in [misses(x, loose)] if m)
    print(f"\\nEvery row as the one before the loose group ({len(ranked)}). Best five:", [("%.1f" % b, k, f"p{p}") for b, k, p in ranked[:5]])
    for label, same in (("all rows", False), ("rows with the same first cord", True)):
        cost = [bits(m) for k, i, x in rows for kk, j, y in rows if (k, i) != (kk, j) and not (k == kk and abs(i-j) == 1)
                and (not same or x[0][0] == y[0][0]) for m in [misses(x, y)] if m]
        hits = sum(c <= real + 1e-9 for c in cost)
        print(f"Unrelated pairs, {label}: {len(cost)}, as good as {real:.1f} bits: {hits}, best {min(cost):.1f} | p {(1+hits)/(1+len(cost)):.5f}, times {tried} ways to join {min(1, tried*(1+hits)/(1+len(cost))):.4f}")
    near = sorted(bits(m) for k, i in linked for m in [misses(row(k, g[k][i]), row(k, g[k][i+1]))] if m)
    print(f"Neighbouring rows on one khipu: {len(near)}, as good: {sum(c <= real + 1e-9 for c in near)}, best five", ["%.1f" % c for c in near[:5]], "middle %.1f" % near[len(near)//2])


# >>> Added after the results
def chain(k):
    """Main groups of six or eight in catalogue order, UR118's loose group back to front, its last eight cords left out."""
    cords = [list(v) for _, v in roles.groupby(sorted(roles.main[k]), roles.group[k].get)]
    out = [v for v in cords if len(v) > 4 and (k, v[0]) != ("UR118", 160)]
    return [list(LOOSE) if k == "UR118" and v[0] == 2 else v for v in out]


def after():
    g = groups()
    last = row("UR119", g["UR119"][-1])
    for v in (102, 192):
        x = row("UR118", LOOSE)
        x[3] = (v, x[3][1])
        print(f"p4 read as {v}: misses", misses(last, x))
    whole = [(k, v, row(k, v)) for k in ("UR119", "UR118") for v in chain(k)]
    fits = lambda x, y: x[-1][0] in (y[-2][0], sum(y[-2]))
    usable = lambda x, y: x[-1][0] and y[-2][0]
    near = [(min(a[1]), min(b[1]), fits(a[2], b[2])) for a, b in zip(whole, whole[1:]) if usable(a[2], b[2])]
    known = [f for a, b, f in near if (a, b) not in ((168, 2), (2, 9))]
    far = [fits(a[2], b[2]) for i, a in enumerate(whole) for j, b in enumerate(whole) if j not in (i, i+1) and usable(a[2], b[2])]
    print(f"Groups in the joined record: {len(whole)}. Last cord = next group's cord before the last:")
    print(f"  at the two joins {[f for a, b, f in near if (a, b) in ((168, 2), (2, 9))]}, other neighbours {sum(known)} of {len(known)}, unrelated {sum(far)} of {len(far)} ({sum(far)/len(far):.3f})")
    print("  first cords", [r[0][0] for _, _, r in whole])
    print("Six-cord groups that fit both neighbours better back to front (cost in bits as recorded -> turned):")
    for k in g:
        for a, b, c in zip(g[k], g[k][1:], g[k][2:]):
            if b[0]-a[0] == 7 and c[0]-b[0] == 7:
                x, y, z = row(k, a), row(k, b), row(k, c)
                pair = [[misses(x, m), misses(m, z)] for m in (y, y[::-1])]
                if all(all(q) for q in pair):
                    old, new = (sum(map(bits, q)) for q in pair)
                    if new < old:
                        print(f"  {k} p{b[0]}: {old:.1f} -> {new:.1f}")
# <<<


if __name__ == "__main__":
    roles.main, roles.sides, roles.group, roles.name = roles.load()
    for stage in STAGES:
        {"ends": ends, "luck": luck, "after": after}[stage]()
