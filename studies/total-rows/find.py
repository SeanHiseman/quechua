"""Search all khipus for rows that add up two or more neighbouring rows, place by place. Run: python studies/total-rows/find.py"""
import random
import sys
from collections import defaultdict
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES


def totals(groups, rng=None):
    """{group: (groups it adds up, exact places, places that can be checked)}: at least three places exact with totals of 10 or more, and six in ten
    of all that can be checked. With rng the places of the total are moved round."""
    sizes, found = defaultdict(list), {}
    for i, g in enumerate(groups):
        if len(g) >= 3:
            sizes[len(g)].append((i, [None if c[2] is None else int(c[2]) for c in g]))
    for n, rs in sizes.items():
        for t, (i, total) in enumerate(rs if len(rs) >= 4 else []):
            if rng:
                s = rng.randrange(1, n)
                total = total[s:]+total[:s]
            for a in range(len(rs)):
                sums, parts = [0]*n, [0]*n
                for b in range(a, len(rs)):
                    if b == t:
                        break
                    for p, v in enumerate(rs[b][1]):
                        sums[p] = None if v is None or sums[p] is None else sums[p]+v
                        parts[p] += bool(v)
                    if sum(x is not None and y is not None and x >= 10 and y <= x for x, y in zip(total, sums)) < 3:
                        break                                   # sums only grow, so three exact places are out of reach
                    if b == a:
                        continue
                    can = [p for p in range(n) if total[p] is not None and sums[p] is not None and (total[p] or sums[p]) and parts[p] >= 2]
                    exact = sum(total[p] == sums[p] >= 10 for p in can)
                    if exact >= 3 and exact >= .6*len(can) and exact > found.get(i, (0, 0))[1]:
                        found[i] = [rs[x][0] for x in range(a, b+1)], exact, len(can)
    return found


def both(a):
    k, groups = a
    rng = random.Random(k)
    return k, totals(groups), sum(len(totals(groups, rng)) for _ in range(20))


if __name__ == "__main__":
    data, best = turned.load()[0], {}
    for k in sorted(data, key=lambda k: (-sum(map(len, data[k])), k)):
        best.setdefault(min(next((f for f in FAMILIES if k in f), {k})), k)
    with Pool(6) as pool:
        r = pool.map(both, [(k, data[k]) for k in sorted(best.values())], 4)
    print(f"{sum(len(t) for _, t, _ in r)} rows on {sum(bool(t) for _, t, _ in r)} khipus; with the places moved round {sum(f for *_, f in r)/20:.1f}")
    for k, t, _ in r:
        if t:
            print(" ", k, "; ".join(f"row {i+1} = rows {min(g)+1}-{max(g)+1} ({len(g)}), {e} of {c} exact" for i, (g, e, c) in sorted(t.items())))
