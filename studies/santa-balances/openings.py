"""Check the colour of subsidiaries and the turnover of two Santa balances."""
import csv
import re
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import pairwise
from pathlib import Path

HERE = Path(__file__).resolve().parent
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
if not MASTER.exists():
    MASTER = next((HERE.parents[2] / "datasets/what-the-khipus-add-up-to-689").rglob(MASTER.name))

# One-based row starts from Bonilla's p231_consenso, except UR090 (P102 colour cut).
interleaved = [1, 8, 15, 22, 28, 34, 41, 48, 55, 62, 69, 76, 82, 89, 96, 103,
               110, 116, 122, 128, 134, 140, 146, 152, 158, 164, 170, 176,
               183, 189, 195, 201, 208, 214, 220, 226, 233, 239, 245, 251,
               258, 264, 270, 276, 283, 289, 295, 301]
santa = {
    "UR087": [interleaved[i::4] for i in range(4)],
    "UR088": [list(range(1, 44, 6))],
    "UR089": [list(range(n, n+60, 6)) for n in (1, 74, 141)],
    "UR090": [[1, 7, 13, 19, 25, 32, 39, 45, 51, 61, 67, 73, 79, 85, 91, 97, 103]],
    "UR091": [list(range(1, 50, 6))],
}
paracas = {
    "UR118": [[2, 18, 25, 32, 39, 46, 53, 60, 67, 74, 81, 88, 104, 111, 118, 125, 132, 139, 146, 153]],
    "UR119": [[2, 9, 16, 23, 30, 46, 53, 60, 67, 74, 81, 88, 95, 111, 118, 125, 133, 140, 147, 154, 161, 168]],
}
pendants, subs = {}, defaultdict(list)
with MASTER.open(encoding="utf-8-sig") as f:
    for r in csv.DictReader(f):
        k = r["kfg_id"]
        if r["tipo"] != "p" or (k not in santa and k not in paracas):
            continue
        if r["nivel"] == "0":
            pendants[k, int(r["cuerda"][1:])] = int(r["valor"])
        if r["nivel"] == "1":
            subs[k, int(r["padre"][1:])].append((r["color"], int(r["valor"])))


def mark(k, n, j, positive=False):
    colours = [c for c, v in subs[k, n+j-1] if not positive or v > 0]
    if not colours or not all(colours):
        return "-"
    return "P" if all(re.fullmatch("[A-Z0-9]+", c) for c in colours) else "M"


def opening(lines):
    return "".join(line.replace("-", "")[0] for line in lines)


def compare(region, positive=False):
    pairs, starts, ends = Counter(), Counter(), Counter()
    shifts, synchronised = Fraction(1), Fraction(1)
    for k, runs in region.items():
        valid = []
        for run in runs:
            lines = ["".join(mark(k, n, j, positive) for n in run) for j in (2, 4)]
            starts[opening(lines)] += 1
            ends[opening([s[::-1] for s in lines])] += 1
            pairs.update(a+b for a, b in zip(*lines) if "-" not in (a, b))
            valid.append({i for i in range(len(run))
                          if opening([s[i:]+s[:i] for s in lines]) == "PM"})
            print(k, run[0], *lines, "PM offsets", sorted(valid[-1]))
            if k != "UR087":
                shifts *= Fraction(len(valid[-1]), len(run))
        joint = Fraction(len(set.intersection(*valid)), len(runs[0]))
        synchronised *= joint
        if k == "UR087":
            shifts *= joint
    print("First", starts, "last", ends, "same row", pairs)
    print("All PM, separate sections", shifts, "same offset per object", synchronised)


compare(santa)
compare(santa, positive=True)
compare(paracas)
print("UR090 with alternative row starts from p231_consenso")
compare({"UR090": [santa["UR090"][0][:9] + list(range(57, 100, 6))]})


def account(k, n, m, j):
    old = pendants[k, n+j-1]
    addition = pendants[k, n+j]
    deduction = sum(v for _, v in subs[k, m+j-1])
    return old, addition, deduction, pendants[k, m+j-1]


for region in (santa, paracas):
    for j in (2, 4):
        eligible, resets = 0, []
        for k, runs in region.items():
            for run in runs:
                for n, m in pairwise(run):
                    old, addition, deduction, new = account(k, n, m, j)
                    if min(old, addition, new) > 0:
                        eligible += 1
                        if old == deduction and addition == new:
                            resets.append((k, n, m))
        print("Field", j, "eligible", eligible, "full offsets", resets)

# Survivor bounds require a closed stock with additions before deductions.
for j in (2, 4):
    low = high = pendants["UR089", 153+j-1]
    for n, m in pairwise(range(153, 184, 6)):
        old, addition, deduction, new = account("UR089", n, m, j)
        assert old + addition - deduction == new
        low, high = max(0, low-deduction), min(high, new)
        print(j, n, m, old, addition, deduction, new, "original units", low, high)
