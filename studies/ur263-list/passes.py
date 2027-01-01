"""Does UR263 repeat one list? Run: python studies/ur263-list/passes.py layout|test|ends|corpus ..."""
import csv
import random
import sys
from collections import Counter
from math import log2
from pathlib import Path

STAGES = sys.argv[1:] or ["layout", "test", "ends", "corpus"]
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "turned-pieces"))
sys.dont_write_bytecode = True
import turned                                                   # loader with the right cord order for UR263

DRAWS = 1000
END = {}


def load():
    """Clusters of UR263 as lists of (number, 2 whole or 1 broken or 0 nothing left, colour); all other khipus as flat lists."""
    khipus, _ = turned.load()
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                whole = r["terminacion"] not in ("B", "R")
                END[r["kfg_id"] or r["kh_id"], r["cuerda"]] = (int(float(r["valor"] or 0)), 2 if whole else 1 if r["nudos"] else 0, r["color"])
    return {k: [[END[k, c[0]] for c in g] for g in gs] for k, gs in khipus.items()}


K = load()
U = K["UR263"]                                                  # clusters 1 to 60, index 0 to 59
back = lambda clusters: [c[::-1] for c in clusters[::-1]]
F1, F2, F3 = back(U[:37]), U[37:44], U[44:]
B, A = back(U[19:34]), back(U[4:18])                            # the two long sections of fragment 1 in reading order, without their closing clusters
LAST = U[52:59]+[U[59][:4]]                                     # clusters 53 to 60 without the closing three cords
FIRST = U[44:51]+[U[51][:5]]                                    # clusters 45 to 52 without the closing three cords
flat = lambda clusters: [c for g in clusters for c in g]


def weights(cords):
    n = Counter(v for v, s, _ in cords if s == 2)
    return {v: log2(sum(n.values())/c) for v, c in n.items()}


W = weights(flat(U))


def pair(x, y, w):
    """Equal numbers earn more when the number is rare. A broken cord counts half if it agrees and nothing if it does not."""
    (a, s, _), (b, t, _) = x, y
    if not s or not t:
        return 0
    if a == b:
        return w.get(a, max(w.values()))*(1 if s == t == 2 else .5)
    return -2 if s == t == 2 else 0


def align(x, y, w=W, path=False):
    """Best local alignment of two rows of cords; a skipped cord costs 1."""
    score, last, best, at, trace = 0, [0]*(len(y)+1), 0, None, {}
    for i, a in enumerate(x, 1):
        row = [0]
        for j, b in enumerate(y, 1):
            m = last[j-1]+pair(a, b, w)
            v = max(0, m, last[j]-1, row[j-1]-1)
            row.append(v)
            if path:
                trace[i, j] = (v, 0 if v == 0 else 1 if v == m else 2 if v == last[j]-1 else 3)
            if v > best:
                best, at = v, (i, j)
        last = row
    if not path:
        return best
    pairs = []
    while at in trace and trace[at][1]:
        i, j = at
        step = trace[at][1]
        if step == 1:
            pairs.append((i-1, j-1))
        at = (i-1, j-1) if step == 1 else (i-1, j) if step == 2 else (i, j-1)
    return best, pairs[::-1]


def luck(piece, lists, seed=1):
    """Total score of a piece against the lists, and how often lists with their clusters in shuffled order do as well."""
    rng, real, hits, top = random.Random(seed), sum(align(piece, flat(q)) for q in lists), 0, 0
    for _ in range(DRAWS):
        s = sum(align(piece, flat(rng.sample(q, len(q)))) for q in lists)
        hits += s >= real-1e-9
        top = max(top, s)
    return real, top, (1+hits)/(1+DRAWS)


def layout():
    show = lambda c: ("?" if not c[1] else str(c[0])+("~" if c[1] == 1 else ""))
    for name, part in (("fragment 1 reversed", F1), ("fragment 2", F2), ("fragment 3", F3)):
        print(name, " | ".join(" ".join(show(c)+("*" if c[2] == "GG" else "") for c in g) for g in part))
    print("* green cord (GG), ~ broken, ? nothing left")


def test():
    print(f"Score, best of {DRAWS} shuffles, p")
    runs = [("1. A against B, both on fragment 1", flat(A), [B]), ("2. last section of fragment 3 against A and B", flat(LAST), [A, B]),
            ("3. first section of fragment 3 against A and B", flat(FIRST), [A, B]), ("4. fragment 2 as recorded", flat(F2), [A, B]), ("4. fragment 2 reversed", flat(F2)[::-1], [A, B]),
            ("control: last section of fragment 3 reversed", flat(LAST)[::-1], [A, B]), ("control: A reversed against B", flat(A)[::-1], [B])]
    for name, piece, lists in runs:
        print(f"  {name:48} {'%.1f, %.1f, %.4f' % luck(piece, lists)}")


def ends():
    """Matching of each piece with B, cord by cord."""
    show = lambda c: ("?" if not c[1] else str(c[0])+("~" if c[1] == 1 else ""))
    label = [f"{34-i}.{j+1}" for i, g in enumerate(B) for j in range(len(g))]
    for name, piece in (("A", flat(A)), ("last section of fragment 3", flat(LAST)), ("first section of fragment 3", flat(FIRST)), ("fragment 2", flat(F2)), ("fragment 2 reversed", flat(F2)[::-1])):
        s, pairs = align(piece, flat(B), path=True)
        print(f"{name}: {s:.1f};", " ".join(f"{label[j]}:{show(flat(B)[j])}={show(piece[i])}" for i, j in pairs))


def corpus():
    """The same list on other khipus?"""
    rng = random.Random(2)
    w = weights([c for k, gs in K.items() for c in flat(gs)])
    rows = {k: flat(gs) for k, gs in K.items() if k != "UR263" and sum(c[1] > 0 for c in flat(gs)) >= 15}
    def best(lists):
        out = []
        for k, r in rows.items():
            r = r[:400]
            for way, x in (("forward", r), ("back", r[::-1])):
                out.append((sum(align(q, x, w) for q in lists), k, way))
        return sorted(out, reverse=True)
    real = best([flat(A), flat(B)])
    print(len(rows), "khipus. Best with the real lists:", [("%.1f" % s, k, d) for s, k, d in real[:8]])
    fake = [best([flat(rng.sample(A, len(A))), flat(rng.sample(B, len(B)))])[0] for _ in range(3)]
    print("Best with shuffled lists:", [("%.1f" % s, k, d) for s, k, d in fake])


# >>> Added after the results
def by_cluster(x, y, places=(0, 1, 2, 3)):
    """Best alignment of two lists cluster by cluster, first cord with first cord and so on; a skipped cluster costs 2."""
    n, m = len(x), len(y)
    t = [[0]*(m+1) for _ in range(n+1)]
    best = (0, 0, 0)
    for i in range(1, n+1):
        for j in range(1, m+1):
            here = sum(pair(a, b, W) for q, (a, b) in enumerate(zip(x[i-1], y[j-1])) if q in places)
            t[i][j] = max(0, t[i-1][j-1]+here, t[i-1][j]-2, t[i][j-1]-2)
            best = max(best, (t[i][j], i, j))
    s, i, j = best
    pairs = []
    while t[i][j] > 0:
        here = sum(pair(a, b, W) for q, (a, b) in enumerate(zip(x[i-1], y[j-1])) if q in places)
        if t[i][j] == t[i-1][j-1]+here:
            pairs.append((i-1, j-1))
            i, j = i-1, j-1
        elif t[i][j] == t[i-1][j]-2:
            i -= 1
        else:
            j -= 1
    return s, pairs[::-1]


def after():
    from math import comb
    rng = random.Random(3)
    print("A against B cluster by cluster, best of 10,000 shuffles, p")
    for name, places in (("all places", (0, 1, 2, 3)), ("first and second cord only", (0, 1)), ("third and fourth cord only", (2, 3))):
        real = by_cluster(A, B, places)[0]
        fake = [by_cluster(rng.sample(A, len(A)), B, places)[0] for _ in range(10000)]
        print(f"  {name:28} {real:.1f}, {max(fake):.1f}, {(1+sum(f >= real-1e-9 for f in fake))/10001:.4f}")
    pairs = by_cluster(A, B)[1]
    show = lambda g: " ".join("?" if not c[1] else str(c[0])+("~" if c[1] == 1 else "") for c in g)
    print("  matched clusters:", "; ".join(f"{34-j}/{18-i}: {show(B[j])} / {show(A[i])}" for i, j in pairs))
    for q in range(3):
        both = [(A[i][q], B[j][q]) for i, j in pairs if len(A[i]) > q and len(B[j]) > q and A[i][q][1] and B[j][q][1]]
        print(f"  cord {q+1}: equal in {sum(a[0] == b[0] for a, b in both)} of {len(both)} with knots or whole on both")
    row = flat(F1)+[(0, 0, "")]+flat(F2)+[(0, 0, "")]+flat(F3)
    read = [i for i, c in enumerate(row) if c[1]]
    nine, green = [i for i in read if row[i][0] == 9], [i for i, c in enumerate(row) if c[2] == "GG"]
    print(f"Cords with a number: {len(read)}; nines {len(nine)}, green cords {len(green)}, nine directly before green {sum(i+1 in green for i in nine)}; chance 1 in {comb(len(read), len(nine)):,}")
    print("  the cord before that:", [show([row[i-1]]) for i in nine], "| ones among readable cords", sum(row[i][0] == 1 for i in read))
    w = weights([c for gs in K.values() for c in flat(gs)])
    score = {k: max(sum(align(q, x, w) for q in (flat(A), flat(B))) for x in (flat(gs), flat(gs)[::-1])) for k, gs in K.items() if k in ("UR262", "UR264", "UR265", "UR280")}
    print("Same find area, corpus score (best shuffled lists reach about 100):", {k: round(v, 1) for k, v in score.items()})
# <<<


if __name__ == "__main__":
    for stage in STAGES:
        {"layout": layout, "test": test, "ends": ends, "corpus": corpus, "after": after}[stage]()
