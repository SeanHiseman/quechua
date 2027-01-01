"""Read UR149 and its companion UR141, broken cords included: decimal places from knot height, then every row and column checked. Run: python studies/ur149-reading/reading.py"""
import csv
import itertools
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "turned-pieces"))
import turned

TENS, UNITS = 8, 18                                             # cm from the main cord: hundreds above the first, units below the second
SETS = [("UR149", 2, 4, 6), ("UR149", 8, 10, 12), ("UR149", 14, None, None), ("UR149", 20, 22, 24), ("UR149", 26, 28, 30), ("UR141", 1, 3, 5)]


def read(row):
    """(lowest, highest possible value, value by height, value as recorded). A place is open if the cord breaks off before it."""
    digits, whole, length = {100: 0, 10: 0, 1: 0}, row["terminacion"] in ("K", "R"), float(row["largo"] or 0)
    for cm, v in re.findall(r"\(([\d.]+),\w\),(\d+)", row["nudos"]):
        digits[100 if float(cm) < TENS else 10 if float(cm) < UNITS else 1] += int(v.rstrip("0") or 0)
    value = sum(p*d for p, d in digits.items())
    last = min([p for p, d in digits.items() if d], default=1000)
    open_ = 0 if whole else sum(9*p for p, reach in ((100, 6.5), (10, 17.5), (1, 30)) if p < last and length < reach)
    return value, value+open_, value, int(float(row["valor"] or 0))


def load(k):
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        rows = {r["cuerda"]: r for r in csv.DictReader(f) if (r["kfg_id"] or r["kh_id"]) == k}
    return [[(c[0], c[1], *read(rows[c[0]]), rows[c[0]]) for c in g] for g in turned.load()[0][k]]


def show(x):
    return f"{x[2]}" if x[2] == x[3] else "?" if x[3] == 999 else f"{x[2]}-{x[3]}"


def verdict(total, parts):
    """exact, one off, possible (a broken cord leaves room), nothing known, or fails"""
    lo, hi = sum(p[2] for p in parts), sum(p[3] for p in parts)
    if total[2] == total[3] and lo == hi:
        gap = abs(total[2]-lo)
        return "exact" if gap == 0 else "one off" if gap == 1 else "FAILS"
    if total[3] == 999 and total[2] == 0 or any(p[3]-p[2] == 999 for p in parts) and total[3] >= lo:
        return "nothing known" if total[3] >= lo else "FAILS"
    return "possible" if lo <= total[3] and total[2] <= hi else "FAILS"


def places(data):
    """Do the heights give the recorded value on whole cords? And where not?"""
    heights = {1: [], 10: [], 100: []}
    for k, groups in data.items():
        for c in (c for g in groups for c in g):
            if c[6]["terminacion"] in ("K", "R"):
                for v, cm in zip(re.findall(r"\),(\d+)", c[6]["nudos"]), re.findall(r"\(([\d.]+)", c[6]["nudos"])):
                    heights[10**(len(v)-1)].append(float(cm))
    print("whole cords, knots by recorded place:", {p: f"{min(h)}-{max(h)} cm ({len(h)}), lowest {sorted(h)[:6]}, highest {sorted(h)[-4:]}" for p, h in heights.items()})
    for k, groups in data.items():
        print(f"   {k}: value by height differs from the recorded one:", [(c[0], c[5], show(c), c[6]["nudos"], c[6]["terminacion"], c[6]["largo"]) for g in groups for c in g if c[4] != c[5]])


def table(data):
    for k, groups in data.items():
        print(k)
        for i, g in enumerate(groups):
            print(f"   {i+1:2} {g[0][0]:5}", " | ".join(show(c) for c in g))


def sums(data):
    """Each set: the first group is the sum of the next two, column by column; the loose cord after each group is the sum of its row."""
    every = Counter()
    for k, a, b, c in SETS:
        g = data[k]
        print(f"{k} set {a}, {b}, {c}")
        if b:
            row = [(verdict(g[a-1][i], (g[b-1][i], g[c-1][i])), f"{show(g[a-1][i])} = {show(g[b-1][i])} + {show(g[c-1][i])}") for i in range(8)]
            row.append((verdict(g[a][0], (g[b][0], g[c][0])), f"loose {show(g[a][0])} = {show(g[b][0])} + {show(g[c][0])}"))
            every.update(("column", v) for v, _ in row)
            print("   columns:", "; ".join(f"{t} [{v}]" for v, t in row))
        for x in filter(None, (a, b, c)):
            v = verdict(g[x][0], g[x-1])
            every["row", v] += 1
            print(f"   row {x}: {show(g[x][0])} = {' + '.join(map(show, g[x-1]))} [{v}]")
    print(dict(every))


def fill(data):
    """Work out the lost numbers: every equation with one open number gives it; where two equations give the same number, they check each other."""
    for k, a, b, c in SETS:
        if not b:
            continue
        g = data[k]
        cells = {(r, i): (x[2], x[3]) for r, n in enumerate((a, b, c)) for i, x in enumerate([*g[n-1], g[n][0]])}
        name = {(r, i): x[0] for r, n in enumerate((a, b, c)) for i, x in enumerate([*g[n-1], g[n][0]])}
        known = {x: v[0] for x, v in cells.items() if v[0] == v[1]}
        rules = [((0, i), [(1, i), (2, i)]) for i in range(9)]+[((r, 8), [(r, i) for i in range(8)]) for r in range(3)]
        found = {}
        while True:
            new = {}
            for total, parts in rules:
                open_ = [x for x in (total, *parts) if x not in known]
                if len(open_) == 1:
                    x = open_[0]
                    v = sum(known[p] for p in parts) if x == total else known[total]-sum(known[p] for p in parts if p != x)
                    new.setdefault(x, []).append(v)
            if not new:
                break
            for x, v in new.items():
                found[name[x]] = (v, show((0, 0, *cells[x])), "fits what is left" if all(cells[x][0] <= y <= cells[x][1] for y in v) else "DOES NOT FIT")
                known[x] = v[0]
        print(f"{k} set {a}, {b}, {c}:", found, "| still open:", [name[x] for x in cells if x not in known])


def luck(data):
    """Every way to take one group of eight and two others; how many columns fit exactly or within one, and how many cannot fit."""
    g = data["UR149"]
    eight = [i for i, x in enumerate(g) if len(x) == 8]
    out = []
    for a in eight:
        for b, c in itertools.combinations([x for x in eight if x != a], 2):
            n = Counter(verdict(g[a][i], (g[b][i], g[c][i])) for i in range(8))
            out.append((n["exact"]+n["one off"]-n["FAILS"], n["exact"]+n["one off"], n["FAILS"], n["possible"], (a+1, b+1, c+1)))
    out.sort(reverse=True)
    print(len(out), "ways; best (fits less failures, fits, failures, possible, groups):")
    for x in out[:6]:
        print("  ", x)
    print("   fits within one:", dict(sorted(Counter(x[1] for x in out).items())))


if __name__ == "__main__":
    data = {k: load(k) for k in ("UR149", "UR141")}
    for stage in (places, table, sums, fill, luck):
        print("==", stage.__name__)
        stage(data)
