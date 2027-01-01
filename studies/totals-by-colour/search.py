"""Search all khipus for groups of totals whose columns are marked by colour and order, as on UR197. Run: python studies/totals-by-colour/search.py outline|power|test"""
import csv
import random
import re
import sys
from collections import defaultdict
from math import log10
from multiprocessing import Pool
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / d) for d in ("turned-pieces", "repeated-lists")]
import turned
from lists import FAMILIES

MODEL = "UR197"                                                 # it raised the question
CHECKS = ("UR1149", "AS156", "UR1120")                          # groups of totals known from the Aschers, looked at while building
SKIP, LONGEST, NEAR, HITS, SWAPS, ROUNDS = 3, 30, 1.3, 3, (.3, 9), 300    # SWAPS: cheap, and never


def load():
    """{khipu: [[(name, colour, number or None, sum of its side cords)]]}, groups of four cords or more, one khipu per family."""
    data, side, best = turned.load()[0], defaultdict(int), {}
    with (turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "1" and r["tipo"] == "p":
                side[r["kfg_id"] or r["kh_id"], r["padre"]] += int(float(r["valor"] or 0))
    for k in sorted(data, key=lambda k: (-sum(map(len, data[k])), k)):
        best.setdefault(min(next((f for f in FAMILIES if k in f), {k})), k)
    return {k: [[(c[0], c[1], None if c[2] is None else int(c[2]), side[k, c[0]]) for c in g] for g in data[k] if len(g) >= 4] for k in sorted(best.values())}


PARTS = {}


def alike(a, b):
    """From 2 for the same colours to -1 for none in common: three times the share of colours that both cords have, less 1."""
    for x in (a, b):
        if x not in PARTS:
            PARTS[x] = frozenset(re.findall(r"[A-Z]+", x))
    both = PARTS[a] | PARTS[b]
    return 3*len(PARTS[a] & PARTS[b])/len(both)-1 if both else 0


def line_up(columns, row, groups, cost):
    """For each column the cord of the row that belongs there, from colour and order alone: the best alignment. columns: [{colour: groups that have it there}].
    A cord fits a column as well as it does on average over the groups. A column may stay empty more cheaply if it often is. Two neighbouring cords may be swapped."""
    n, m, memo = len(columns), len(row), {}
    empty = [max(.1, 1.5*sum(c.values())/groups) for c in columns]

    def fit(i, colour):
        if (i, colour) not in memo:
            memo[i, colour] = sum(k*alike(c, colour) for c, k in columns[i].items())/groups
        return memo[i, colour]

    def swap(i, j):
        return s[i-2][j-2]+fit(i-1, row[j-2][1])+fit(i-2, row[j-1][1])-cost if i > 1 and j > 1 else -1e9
    s = [[-j for j in range(m+1)]]
    for i in range(1, n+1):
        s.append([s[-1][0]-empty[i-1]]+[0]*m)
        for j in range(1, m+1):
            s[i][j] = max(s[i-1][j-1]+fit(i-1, row[j-1][1]), s[i-1][j]-empty[i-1], s[i][j-1]-1, swap(i, j))
    out, i, j = [None]*n, n, m
    while i and j:
        if s[i][j] == s[i][j-1]-1:                              # with equal choices the later cord is the extra one
            j -= 1
        elif s[i][j] == s[i-1][j-1]+fit(i-1, row[j-1][1]):
            i, j = i-1, j-1
            out[i] = j
        elif s[i][j] == swap(i, j):
            out[i-1], out[i-2] = j-2, j-1
            i, j = i-2, j-2
        else:
            i -= 1
    return s[n][m], out


def columns_of(rows, memo, cost):
    """{group: [its cord in each column]} for groups of like size. rows: {group: cords}. The columns start from the most typical group, the one that lines up best with all others,
    and are then lined up twice more with what all groups show in each column."""
    def score(a, b):
        if (a, b) not in memo:
            memo[a, b] = line_up([{x[1]: 1} for x in rows[a]], rows[b], 1, cost)[0]
        return memo[a, b]
    typical = max(rows, key=lambda a: (sum(score(a, b) for b in rows if b != a), -a))
    columns, total = [{x[1]: 1} for x in rows[typical]], 1
    for _ in range(3):
        lined = {g: line_up(columns, row, total, cost)[1] for g, row in rows.items()}
        total = len(rows)
        columns = [{} for _ in columns]
        for g, row in lined.items():
            for c, x in zip(columns, row):
                if x is not None:
                    c[rows[g][x][1]] = c.get(rows[g][x][1], 0)+1
    return lined


def prepare(a):
    """[(head, numbers of 10 or more by column, {column: {sum: runs}}, runs)] for one khipu. A run is two or more neighbouring groups of like size, up to three groups away from the head.
    A column sum needs two numbers; it is taken with and without side cords."""
    k, groups, *only = a
    out = []
    memos = {cost: {} for cost in SWAPS}
    for h, cost in [(h, cost) for h in only or range(len(groups)) for cost in SWAPS]:
        head = groups[h]
        if sum((x[2] or 0) >= 10 for x in head) < HITS:
            continue
        near = [j for j in range(max(0, h-LONGEST), min(len(groups), h+LONGEST+1)) if .6 <= len(groups[j])/len(head) <= 1/.6]
        if len(near) < 3:
            continue
        lined = columns_of({j: groups[j] for j in near}, memos[cost], cost)
        own = lined.pop(h)
        want = {c: head[x][2] for c, x in enumerate(own) if x is not None and (head[x][2] or 0) >= 10}
        if len(want) < HITS:
            continue
        sums, runs = defaultdict(lambda: defaultdict(set)), []
        for step in (1, -1):
            for skip in range(SKIP+1):
                total, n = [[0, 0, 0] for _ in own], 0
                j = h+step*(skip+1)
                while j in lined:
                    n += 1
                    for c, x in enumerate(lined[j]):
                        if x is not None:
                            v, s = groups[j][x][2] or 0, groups[j][x][3]
                            total[c][0] += v
                            total[c][1] += v+s
                            total[c][2] += bool(v or s)
                    if n >= 2:
                        runs.append((h+step*(skip+1), j))
                        for c in range(len(own)):
                            if total[c][2] >= 2:
                                for t in {total[c][0], total[c][1]}:
                                    sums[c][t].add(len(runs)-1)
                    j += step
        if runs:
            out.append((h, want, {c: dict(v) for c, v in sums.items()}, runs))
    return k, out


def likes(v):
    """(unit, lowest, highest, how many): numbers up to 1.3 times larger or smaller, with as many zeros at the end."""
    unit = 1
    while v % (unit*10) == 0:
        unit *= 10
    low, high = int(v/NEAR), int(v*NEAR)
    return unit, low, high, high//unit-(low-1)//unit-high//(unit*10)+(low-1)//(unit*10)


def best(want, sums):
    """(score, run, columns that fit). Score of a run: for each exact column how rare it is by chance (-log10), less 0.3 for each column tested."""
    hits = defaultdict(list)
    for c, v in want.items():
        for run in sums.get(c, {}).get(v, ()):
            hits[run].append(c)
    top = (0, None, [])
    for run, cs in hits.items():
        if len(cs) >= HITS:
            top = max(top, (sum(log10(max(1, likes(want[c])[3]/2)) for c in cs)-.3*len(want), run, cs))
    return top


def other(v, rng):
    unit, low, high, _ = likes(v)
    while True:
        x = rng.randint(-(-low//unit), high//unit)*unit
        if x % (unit*10):
            return x


def scrambled(a):
    """{kind of luck: best score of every khipu}. numbers: every total is replaced by a number like it. columns: the totals are compared with other columns, moved along together."""
    ready, seed = a
    out = {"numbers": [], "columns": []}
    for k, heads in ready:
        rng = random.Random(f"{k}{seed}")
        one = two = 0
        for _, want, sums, _ in heads:
            one = max(one, best({c: other(v, rng) for c, v in want.items()}, sums)[0])
            n = max(want)+1
            move = rng.randrange(1, n)
            two = max(two, best({(c+move) % n: v for c, v in want.items()}, sums)[0])
        out["numbers"].append(one)
        out["columns"].append(two)
    return out


def everything():
    """(all khipus made ready, lowest score that luck reaches on no more than one khipu in two whole searches)"""
    data = load()
    with Pool(6) as pool:
        ready = pool.map(prepare, sorted(data.items(), key=lambda x: -len(x[1])), 1)
        rest = [(k, h) for k, h in ready if h and k != MODEL]
        fake = pool.map(scrambled, [(rest, i) for i in range(ROUNDS)], 5)
    limit = 0
    for kind in ("numbers", "columns"):
        scores = sorted((x for f in fake for x in f[kind]), reverse=True)
        limit = max(limit, scores[ROUNDS//2]+1e-9)
        print(f"luck, other {kind}: 99.9% of khipus score below {scores[len(scores)//1000]:.2f}; limit {scores[ROUNDS//2]:.2f}")
    return data, dict(ready), limit


def finds(k, groups, heads, limit):
    """Every head above the limit, best first: (score, head, run, [(name, colour, total)], how many totals tested)"""
    out = {}
    for h, want, sums, runs in heads:
        score, run, cs = best(want, sums)
        if score > limit and score > out.get(h, (0,))[0]:
            left = [x for x in groups[h] if x[2] in [want[c] for c in cs]]
            out[h] = score, h, runs[run], [(x[0], x[1], x[2]) for x in left], len(want), sorted(want[c] for c in cs)
    return sorted(out.values(), key=lambda x: -x[0])


def outline():
    data, ready, limit = everything()
    heads = {k: h for k, h in ready.items() if h and k != MODEL}
    print(f"{len(heads)} khipus with {len({(k, x[0]) for k, h in heads.items() for x in h})} groups that could hold totals; limit {limit:.2f}")
    for k in (MODEL, *CHECKS):
        print(f"   {k}:", [(round(f[0], 2), f"group {f[1]+1}, sums of groups {f[2][0]+1} to {f[2][1]+1}", f[5]) for f in finds(k, data[k], ready.get(k, []), 0)[:2]])


def plant(a):
    """On one khipu a group gets the sums of three to seven groups after it, for some of its columns. Found: a score above the limit."""
    k, groups, share, limit, seed = a
    rng = random.Random(f"{k}{seed}")
    n = rng.randint(3, 7)
    places = [h for h in range(len(groups)-n) if all(.6 <= len(groups[j])/len(groups[h]) <= 1/.6 for j in range(h+1, h+n+1))]
    if not places:
        return share, None
    h = rng.choice(places)
    lined = columns_of({j: groups[j] for j in range(h, h+n+1)}, {}, 9)
    own, head = lined.pop(h), list(groups[h])
    for c, x in enumerate(own):
        if x is not None:
            total = sum(groups[j][row[c]][2] or 0 for j, row in lined.items() if row[c] is not None)
            name, colour, old, side = head[x]
            head[x] = name, colour, total if rng.random() < share else old and other(max(total, 10), rng), side
    return share, max((best(w, s)[0] for _, w, s, _ in prepare((k, groups[:h]+[head]+groups[h+1:], h))[1]), default=0) > limit


def power():
    data, ready, limit = everything()
    use = [k for k, h in ready.items() if h and k != MODEL]
    with Pool(6) as pool:
        got = pool.map(plant, [(k, data[k], share, limit, 1) for share in (.3, .5, .75, 1) for k in use], 4)
    for share in (.3, .5, .75, 1):
        v = [ok for s, ok in got if s == share and ok is not None]
        print(f"{share:.0%} of the columns add up: found on {sum(v)} of {len(v)} khipus ({sum(v)/len(v):.0%})")


def test():
    sys.path.insert(0, str(HERE.parent / "total-rows"))
    from rows import RULE_FROM, TOTALS
    known = set(TOTALS) | set(RULE_FROM)
    data, ready, limit = everything()
    got = {k: f for k, h in ready.items() if (f := finds(k, data[k], h, limit))}
    new = [k for k in got if k != MODEL and k not in known]
    print(f"limit {limit:.2f}: {len([k for k in got if k != MODEL])} khipus found, no more than 0.5 by luck; {len(new)} without known rows of totals")
    print("known rows of totals, not found:", sorted(k for k in known if k not in got and k in ready and ready[k]))
    for k, f in sorted(got.items(), key=lambda x: -x[1][0][0]):
        print(f"{k}{' (model)' if k == MODEL else ' (known)' if k in known else ' NEW'}")
        for score, h, run, cords, tested, fits in f[:3]:
            print(f"   score {score:.1f}: group from {data[k][h][0][0]} ({len(data[k][h])} cords) = groups from {data[k][min(run)][0][0]} to {data[k][max(run)][-1][0]} ({abs(run[1]-run[0])+1}); {len(fits)} of {tested} totals fit: {fits}")


# >>> Added 1 January 2027, after the search: weaker finds, and why known khipus were missed
def once(want, sums):
    """The best score if equal totals of one group count once."""
    top = 0
    for run in {r for c, v in want.items() for r in sums.get(c, {}).get(v, ())}:
        fits = {v for c, v in want.items() if run in sums.get(c, {}).get(v, ())}
        if len(fits) >= HITS:
            top = max(top, sum(log10(max(1, likes(v)[3]/2)) for v in fits)-.3*len(set(want.values())))
    return top


def more():
    sys.path.insert(0, str(HERE.parent / "total-rows"))
    from rows import RULE_FROM, TOTALS
    known = set(TOTALS) | set(RULE_FROM) | {MODEL, "KH0049"}
    data = load()
    with Pool(6) as pool:
        ready = dict(pool.map(prepare, sorted(data.items(), key=lambda x: -len(x[1])), 1))
        rest = [(k, h) for k, h in ready.items() if h and k not in known]
        fake = pool.map(scrambled, [(rest, i) for i in range(200)], 5)
    real = {k: max(best(w, s)[0] for _, w, s, _ in h) for k, h in rest}
    print(f"{len(rest)} khipus without known totals")
    for t in (1e-9, .25, .5, .75, 1):
        luck = [[sum(x > t for x in f[kind]) for f in fake] for kind in ("numbers", "columns")]
        n = sum(x > t for x in real.values())
        print(f"   score above {t:.2f}: {n} khipus; by luck {sum(luck[0])/200:.2f} (numbers), {sum(luck[1])/200:.2f} (columns); as many in {sum(x >= n for x in luck[1])} of 200 (columns)")
    print("   best:", sorted(((round(x, 2), k) for k, x in real.items() if x > 0), reverse=True))
    print("AS066 if equal totals count once:", round(max(once(w, s) for _, w, s, _ in ready["AS066"]), 2), "| UR149:", round(max(once(w, s) for _, w, s, _ in ready["UR149"]), 2))
    for k in sorted(known):
        if k in data:
            top = (0, 0)
            for _, want, sums, runs in ready.get(k, []):
                for r in range(len(runs)):
                    top = max(top, (sum(r in sums.get(c, {}).get(v, ()) for c, v in want.items()), len(want)))
            print(f"   {k}: groups of four or more cords {len(data[k])}, tested heads {len({x[0] for x in ready.get(k, [])})}, most columns that fit at once {top[0]} of {top[1]}")
        else:
            print(f"   {k}: another khipu of its family stands for it")


def loose(want, sums):
    """(score, fits, run) with two exact columns or more, equal totals once, and no cost for the totals tested"""
    runs = defaultdict(set)
    for c, v in want.items():
        for r in sums.get(c, {}).get(v, ()):
            runs[r].add(v)
    return max(((sum(log10(max(1, likes(v)[3]/2)) for v in f), sorted(f), r) for r, f in runs.items() if len(f) >= 2), default=(0, [], None))


def own_luck(a):
    """One khipu against itself: how often its totals, each replaced by a number like it (equal ones by the same), fit as well."""
    k, heads, rounds = a
    rng = random.Random(k)
    top = max((loose(w, s)+(h, r) for h, w, s, r in heads), key=lambda x: x[0])
    if not top[0]:
        return 1, k, top
    hit = 0
    for _ in range(rounds):
        new = [{v: other(v, rng) for v in set(w.values())} for _, w, _, _ in heads]
        hit += max(loose({c: n[v] for c, v in w.items()}, s)[0] for n, (_, w, s, _) in zip(new, heads)) >= top[0]
    return (hit+1)/(rounds+1), k, top


def small():
    sys.path.insert(0, str(HERE.parent / "total-rows"))
    from rows import RULE_FROM, TOTALS
    known, data = set(TOTALS) | set(RULE_FROM) | {MODEL, "KH0049"}, load()
    with Pool(6) as pool:
        ready = [(k, h, 1000) for k, h in pool.map(prepare, sorted(data.items(), key=lambda x: -len(x[1])), 1) if h]
        got = sorted(pool.map(own_luck, ready, 1))
    new = [x for x in got if x[1] not in known]
    print(f"{len(new)} khipus without known totals; p of .05 or less: {sum(x[0] <= .05 for x in new)} (luck: {.05*len(new):.0f} at most), .01 or less: {sum(x[0] <= .01 for x in new)} (luck: {.01*len(new):.0f})")
    for i, (p, k, (score, fits, run, h, runs)) in enumerate(got):
        if p <= .05:
            a, b = sorted(runs[run])
            print(f"   {k}{' (known)' if k in known else ''}: p {p:.3f}, score {score:.1f}, group from {data[k][h][0][0]} = groups {data[k][a][0][0]} to {data[k][b][-1][0]} ({b-a+1}), fits {fits} of {sorted({x[2] for x in data[k][h] if (x[2] or 0) >= 10})}")
    print("   best corrected p of the new ones (Benjamini-Hochberg):", round(min(x[0]*len(new)/(i+1) for i, x in enumerate(new)), 3))
# <<< end of addition


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test, "more": more, "small": small}[stage]()
