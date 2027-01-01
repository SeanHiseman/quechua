"""UR197 read from end to end. Run: python studies/ur197-reading/reading.py table|sums|luck"""
import csv
import re
import sys
from itertools import combinations
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data" / "maestro_cuerdas.csv"
# The place of each cord in the common order of columns, set from colour and order. "." is a cord without a counterpart. Letters are in the order of the cords.
ROWS = {4: "0ABDCEFGHIJKLMN", 5: "0ABCDEFGHIKLMN",
        6: "0ABCDEGFHIJKLM", 7: "ABCDEFHIJKLM", 8: "0ABCDEFGH.IJKLM", 9: "ABCDEFGHIKLM", 10: "ABCDEFGHIJKLM", 11: "ABCDFEHIJKLM", 12: "ABCD.EFH.IJKLMN",
        14: "ABCDFEHIKJML", 15: "ABCDEFGHIJKLM", 16: "ABCEFGHIJKLM", 17: "ABCDEFGHIJKLM", 18: "ABCDEFGHJKLM", 19: "ABCDEFGHIJKLM", 20: "ABCDEFGHIJKLM"}
FIRST, SECOND = range(6, 13), range(14, 21)                     # before and after the bunch of loose cords (group 13)
MISREAD = {"p190": 10}                                          # recorded as 100, but its one knot sits at 14.5 cm, where the tens are


def load():
    """{group: [(name, colour, number or None if broken, sum of its side cords)]}; p6 belongs to the group after it."""
    rows = [r for r in csv.DictReader(DATA.open(encoding="utf-8-sig")) if (r["kfg_id"] or r["kh_id"]) == "UR197" and r["tipo"] == "p"]
    side, out = {}, {}
    for r in rows:
        if r["nivel"] != "0":
            side[r["padre"]] = side.get(r["padre"], 0)+int(r["valor"] or 0)
    for r in rows:
        if r["nivel"] == "0":
            n = MISREAD.get(r["cuerda"], int(r["valor"] or 0))
            broken = r["terminacion"] == "B"
            out.setdefault(4 if r["cuerda"] == "p6" else int(r["grupo"]), []).append((r["cuerda"], r["color"], None if broken and not n else n, side.get(r["cuerda"], 0), broken))
    return out


def columns(data):
    """{group: {column: (number, side cords, broken, colour, name)}}"""
    out = {}
    for g, order in ROWS.items():
        assert len(order) == len(data[g]), (g, len(order), len(data[g]))
        out[g] = {c: (n, s, b, colour, name) for c, (name, colour, n, s, b) in zip(order, data[g]) if c != "."}
    return out


def add(cols, groups, c):
    """(sum with side cords, side cords, cords with a lost or uncertain number)"""
    v = [cols[g][c] for g in groups if c in cols[g]]
    return sum((n or 0)+s for n, s, *_ in v), sum(s for _, s, *_ in v), sum(b for _, _, b, *_ in v)


def table():
    data = load()
    cols = columns(data)
    for g in sorted(data):
        if g in cols:
            print(f"{g:>2}", " ".join(f"{c}:{'?' if (x := cols[g][c])[0] is None else x[0]}{'~' if x[2] and x[0] else ''}{f'+{x[1]}' if x[1] else ''}" for c in "0ABCDEFGHIJKLMN" if c in cols[g]),
                  "| extra", [(n, v) for (n, _, v, *_), c in zip(data[g], ROWS[g]) if c == "."] or "")
        else:
            print(f"{g:>2}", [(n, c, v, s) for n, c, v, s, _ in data[g]])
    for c in "0ABCDEFGHIJKLMN":
        print(c, [re.sub(r"\(.*?\)", "", cols[g][c][3]) for g in ROWS if c in cols[g]])


def sums():
    data = load()
    cols = columns(data)
    for name, head, groups in (("first", 4, FIRST), ("second", 5, SECOND)):
        print(f"{name} half: group {head} against groups {groups[0]} to {groups[-1]}")
        for c in "0ABCDEFGHIJKLMN":
            total, side, lost = add(cols, groups, c)
            h = cols[head].get(c)
            print(f"   {c}: {'-' if h is None else '?' if h[0] is None else h[0]}{f' (+{h[1]})' if h and h[1] else ''} | column {total}{f' (of this {side} on side cords)' if side else ''}{f', {lost} broken' if lost else ''}", "<- exact" if h and h[0] and h[0] in (total, total-side) else "")
        known = lambda g: sum((n or 0)+s for _, _, n, s, _ in data[g])
        print(f"   all known numbers: group {head}: {known(head)}; groups below {sum(known(g) for g in groups)}, broken without a number {sum(n is None for g in groups for _, _, n, *_ in data[g])}")
    print("opening:", [(n, c, v, s) for g in (0, 1, 2) for n, c, v, s, _ in data[g]])


def matches(cols, head, groups):
    return sum(1 for c, h in cols[head].items() if h[0] and (t := add(cols, groups, c)) and h[0] in (t[0], t[0]-t[1]))


def luck():
    """All 3,432 ways to give seven of the 14 groups to group 4 and the other seven to group 5."""
    cols = columns(load())
    every = [*FIRST, *SECOND]
    real = matches(cols, 4, FIRST), matches(cols, 5, SECOND)
    fake = [(matches(cols, 4, a), matches(cols, 5, [g for g in every if g not in a])) for a in combinations(every, 7)]
    print(f"columns that fit exactly: {real[0]} + {real[1]}; average over all {len(fake)} divisions {sum(a for a, _ in fake)/len(fake):.2f} + {sum(b for _, b in fake)/len(fake):.2f}")
    print("   as many on group 4:", sum(a >= real[0] for a, _ in fake), "; on group 5:", sum(b >= real[1] for _, b in fake), "; together:", sum(a+b >= sum(real) for a, b in fake))


def more():
    """How near are all columns, how do the halves fit the opening, and do the knots sit where their place demands?"""
    data = load()
    cols = columns(data)
    every = [*FIRST, *SECOND]
    both = [(a, [g for g in every if g not in a]) for a in combinations(every, 7)]
    def away(head, groups):                                     # sum of the differences between a total and its column, totals of 10 or more
        return sum(abs(h[0]-add(cols, groups, c)[0]) for c, h in cols[head].items() if h[0] and h[0] >= 10)
    real = away(4, FIRST), away(5, SECOND)
    fake = [(away(4, a), away(5, b)) for a, b in both]
    print(f"distance of all totals from their columns: {real[0]} + {real[1]}; average {sum(a for a, _ in fake)/len(fake):.0f} + {sum(b for _, b in fake)/len(fake):.0f}; as near: group 4 {sum(a <= real[0] for a, _ in fake)}, group 5 {sum(b <= real[1] for _, b in fake)}, together {sum(a+b <= sum(real) for a, b in fake)} of {len(fake)}")
    known = {g: sum((n or 0)+x for _, _, n, x, _ in data[g]) for g in every}
    one, two = sum(known[g] for g in FIRST), sum(known[g] for g in SECOND)
    print(f"opening: 2979 - {one} = {2979-one} and 1668 - {two} = {1668-two} left for lost numbers; divisions where both halves stay below: {sum(sum(known[g] for g in a) <= 2979 and sum(known[g] for g in b) <= 1668 for a, b in both)}")
    rows = [r for r in csv.DictReader(DATA.open(encoding="utf-8-sig")) if r["nudos"]]
    at = {}
    for r in rows:
        if (r["kfg_id"] or r["kh_id"]) == "UR197" and r["tipo"] == "p" and r["nivel"] == "0" and int(r["grupo"]) >= 4:
            for n, kind, h, v in re.findall(r"(\d+)([SLE])\(([\d.]+),\w\),(\d+)", r["nudos"]):
                at.setdefault(len(v), []).append((float(h), r["cuerda"]))
    for d, v in sorted(at.items()):
        v.sort()
        print(f"numbers with {d} digits: knots at {v[0][0]} to {v[-1][0]} cm; lowest and highest", v[:2], v[-3:])
    big = {}
    for r in csv.DictReader(DATA.open(encoding="utf-8-sig")):
        k = r["kfg_id"] or r["kh_id"]
        if k != "UR197" and int(float(r["valor"] or 0)) in (2170, 3343, 4657, 2979, 1668, 4647, 5513):
            big.setdefault(int(float(r["valor"])), []).append((k, r["cuerda"]))
    print("opening numbers on other khipus:", big)


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["table", "sums", "luck", "more"]:
        {"table": table, "sums": sums, "luck": luck, "more": more}[stage]()
