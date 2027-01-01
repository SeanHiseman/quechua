"""The search of totals-by-colour once more, with the knots on broken cords left in. Run: python studies/totals-broken-cords/search.py outline|power|test"""
import csv
import random
import re
import sys
from collections import defaultdict
from math import log10
from multiprocessing import Pool
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "totals-by-colour"))
import search as old

MODELS = ("UR149", "UR141", "UR197")
KNOWN = ("KH0049", "UR1120", "UR1143", "UR1149")                # found by the first search
SKIP, LONGEST, HITS, NEAR, ROUNDS = 3, 10, 3, 1.3, 300
LOST = (0, None)                                                # nothing is left of the number


def load():
    """{khipu: [[(name, colour, (lowest, highest) number)]]}: groups of four cords or more, one khipu per family. A whole cord has one number.
    A broken cord keeps its knots: if units (long or eight knots) are among them, the number is complete. If not, the lowest knots get the decimal place
    whose usual height on this khipu is nearest, and all lower places are open."""
    rows, heights = {}, defaultdict(lambda: defaultdict(list))
    with (old.turned.DATA / "maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                k = r["kfg_id"] or r["kh_id"]
                r["knots"] = [(t, float(h), int(v)) for t, h, v in re.findall(r"\d+([A-Z]*)\(([\d.]+),\w?\),(\d+)", r["nudos"])]
                rows[k, r["cuerda"]] = r
                if r["terminacion"] in ("K", "R"):
                    for _, h, v in r["knots"]:
                        if h and v:
                            heights[k][len(str(v))-1].append(h)
    out = {}
    for k, groups in old.load().items():
        usual = {p: median(h) for p, h in heights[k].items() if len(h) >= 3}

        def number(c):
            r = rows[k, c[0]]
            if c[2] is not None:
                return c[2], c[2]
            if r["terminacion"] != "B" or not r["knots"]:
                return LOST
            value = sum(v for *_, v in r["knots"])
            kind, h, v = r["knots"][-1]
            if kind in ("L", "E") or v % 10:
                return value, value
            was = len(str(v))-1
            place = min(usual, key=lambda p: abs(usual[p]-h)) if usual and h else was
            if place == 0:
                place = was
            value = value*10**place//10**was
            return value, value+10**place-1
        out[k] = [[(c[0], c[1], number(c)) for c in g] for g in groups]
    return out


def prepare(a):
    """[(head, totals by column, {column: [(run, lowest, highest sum)]}, runs)]. Runs of two to ten neighbouring groups of like size, up to three groups away. A lost number leaves the sum open."""
    k, groups, *only = a
    out, memos = [], {cost: {} for cost in old.SWAPS}
    for h, cost in [(h, cost) for h in only or range(len(groups)) for cost in old.SWAPS]:
        head = groups[h]
        if sum(x[2][1] is not None and x[2][0] >= 10 for x in head) < HITS:
            continue
        near = [j for j in range(max(0, h-old.LONGEST), min(len(groups), h+old.LONGEST+1)) if .6 <= len(groups[j])/len(head) <= 1/.6]
        if len(near) < 3:
            continue
        lined = old.columns_of({j: groups[j] for j in near}, memos[cost], cost)
        own = lined.pop(h)
        want = {c: head[x][2] for c, x in enumerate(own) if x is not None and head[x][2][1] is not None and head[x][2][0] >= 10}
        if len(want) < HITS:
            continue
        sums, runs = defaultdict(list), []
        for step in (1, -1):
            for skip in range(SKIP+1):
                total, n, j = [[0, 0, 0, True] for _ in own], 0, h+step*(skip+1)
                while j in lined and n < LONGEST:
                    n += 1
                    for c, x in enumerate(lined[j]):
                        if x is not None:
                            lo, hi = groups[j][x][2]
                            if hi is None:
                                total[c][3] = False
                            else:
                                total[c][0] += lo
                                total[c][1] += hi
                                total[c][2] += lo > 0
                    if n >= 2:
                        runs.append((h+step*(skip+1), j))
                        for c in want:
                            lo, hi, some, whole = total[c]
                            if some >= 2 and whole:
                                sums[c].append((len(runs)-1, lo, hi))
                    j += step
        if runs and len(sums) >= HITS:
            out.append((h, want, dict(sums), runs))
    return k, out


def weight(t, lo, hi):
    """How much a fit says (-log10 of its chance): a total t against a sum lo to hi. 0 if it says little."""
    if t[0] == t[1] and lo == hi:
        return log10(max(1, old.likes(t[0])[3]/2))
    return log10(max(1, (NEAR-1/NEAR)*(t[0]+t[1])/2/(t[1]-t[0]+hi-lo+1)/2))


def best(want, sums):
    """(score, run, columns that fit). Equal totals count once. Each total tested costs 0.3."""
    hits = defaultdict(dict)
    for c, t in want.items():
        for run, lo, hi in sums.get(c, ()):
            if lo <= t[1] and t[0] <= hi:
                w = weight(t, lo, hi)
                if w and w > hits[run].get(t, (0,))[0]:
                    hits[run][t] = w, c
    top, cost = (0, None, []), .3*len(set(want.values()))
    for run, f in hits.items():
        if len(f) >= HITS:
            top = max(top, (sum(w for w, _ in f.values())-cost, run, sorted(c for _, c in f.values())))
    return top


def other(t, rng):
    """A total like t, as well preserved."""
    if t[0] == t[1]:
        return (old.other(t[0], rng),)*2
    width = t[1]-t[0]+1
    x = int(rng.uniform(t[0]/NEAR, t[1]*NEAR))//width*width
    return x, x+width-1


def scrambled(a):
    """Best score of every khipu by luck: totals replaced by numbers like them (equal ones alike), or compared with other columns, moved along together."""
    ready, seed = a
    out = {"numbers": {}, "columns": {}}
    for k, heads in ready:
        rng = random.Random(f"{k}{seed}")
        one = two = 0
        for _, want, sums, _ in heads:
            new = {t: other(t, rng) for t in sorted(set(want.values()))}
            one = max(one, best({c: new[t] for c, t in want.items()}, sums)[0])
            cs = sorted(want)
            move = rng.randrange(1, len(cs))
            two = max(two, best({c: want[cs[(i+move) % len(cs)]] for i, c in enumerate(cs)}, sums)[0])
        out["numbers"][k], out["columns"][k] = one, two
    return out


def rare(score, luck):
    """A find: a score above 0 that this khipu's own luck reaches in no more than 1% of the rounds, in both ways."""
    return score > 0 and all(sum(x >= score for x in v) <= len(v)*.01 for v in luck)


def everything():
    """(khipus, khipus made ready, {khipu: (luck with other numbers, luck with other columns)})"""
    data = load()
    with Pool(6) as pool:
        ready = {k: h for k, h in pool.map(prepare, sorted(data.items(), key=lambda x: -len(x[1])), 1) if h}
        fake = pool.map(scrambled, [(list(ready.items()), i) for i in range(ROUNDS)], 4)
    luck = {k: tuple([f[kind][k] for f in fake] for kind in ("numbers", "columns")) for k in ready}
    for i, kind in enumerate(("numbers", "columns")):
        n = sum(rare(x, v) for k, v in luck.items() if k not in MODELS+KNOWN for x in v[i])
        print(f"luck, other {kind}: {n/ROUNDS:.2f} finds in a whole search")
    return data, ready, luck


def finds(groups, heads):
    """The best run of every group of totals, best first: (score, group, run, [(total, sum)], totals tested)"""
    out = {}
    for h, want, sums, runs in heads:
        score, run, cs = best(want, sums)
        if score > out.get(h, (0,))[0]:
            out[h] = score, h, runs[run], [(want[c], next((lo, hi) for r, lo, hi in sums[c] if r == run)) for c in cs], len(want)
    return sorted(out.values(), reverse=True)


def line(k, data, f):
    say = lambda t: f"{t[0]}" if t[0] == t[1] else f"{t[0]}-{t[1]}"
    return (f"score {f[0]:.1f}: group from {data[k][f[1]][0][0]} ({len(data[k][f[1]])} cords) = {abs(f[2][1]-f[2][0])+1} groups from {data[k][min(f[2])][0][0]} to {data[k][max(f[2])][-1][0]}; "
            f"{len(f[3])} of {f[4]} totals fit: " + ", ".join(f"{say(t)} = {say(v)}" for t, v in f[3]))


def outline():
    data, ready, luck = everything()
    print(f"{len(ready)} khipus with {len({(k, x[0]) for k, h in ready.items() for x in h})} groups that could hold totals")
    for k in MODELS+KNOWN:
        f = finds(data[k], ready.get(k, []))
        print(f"   {k}:", (line(k, data, f[0]), "FOUND" if rare(f[0][0], luck[k]) else "not rare enough") if f else "no score")


def plant(a):
    """One group gets the sums of two to seven groups after it, for a share of its columns. Broken numbers of the parts get a value that their knots allow; every total stays as well preserved as it is."""
    k, groups, share, seed = a
    rng = random.Random(f"{k}{seed}")
    n = rng.randint(2, 7)
    places = [h for h in range(len(groups)-n) if all(.6 <= len(groups[j])/len(groups[h]) <= 1/.6 for j in range(h+1, h+n+1))]
    if not places:
        return share, None
    h = rng.choice(places)
    lined = old.columns_of({j: groups[j] for j in range(h, h+n+1)}, {}, 9)
    own, head = lined.pop(h), list(groups[h])
    for c, x in enumerate(own):
        if x is None or head[x][2][1] is None:
            continue
        total = 0
        for j, row in lined.items():
            if row[c] is not None:
                lo, hi = groups[j][row[c]][2]
                total += rng.randint(lo, lo+100 if hi is None else hi)
        t = head[x][2]
        if rng.random() >= share:
            total = old.other(max(total, 10), rng)
        width = t[1]-t[0]+1
        head[x] = head[x][0], head[x][1], (total//width*width, total//width*width+width-1)
    heads = prepare((k, groups[:h]+[head]+groups[h+1:], h))[1]
    score = max((best(w, s)[0] for _, w, s, _ in heads), default=0)
    if not score:
        return share, False
    fake = [scrambled(([(k, heads)], i)) for i in range(100)]
    return share, rare(score, [[f[kind][k] for f in fake] for kind in ("numbers", "columns")])


def power():
    data = load()
    with Pool(6) as pool:
        got = pool.map(plant, [(k, g, share, 1) for share in (.3, .5, .75, 1) for k, g in data.items() if k not in MODELS+KNOWN], 8)
    for share in (.3, .5, .75, 1):
        v = [ok for s, ok in got if s == share and ok is not None]
        print(f"{share:.0%} of the columns add up: found on {sum(v)} of {len(v)} khipus ({sum(v)/len(v):.0%})")


def test():
    data, ready, luck = everything()
    got = sorted(((f[0][0], k, f) for k, h in ready.items() if (f := finds(data[k], h))), reverse=True)
    print(f"{len(ready)} khipus tested; finds without the models and known ones: {[k for x, k, _ in got if rare(x, luck[k]) and k not in MODELS+KNOWN]}")
    for x, k, f in got:
        print(f"{k}{' (model)' if k in MODELS else ' (known)' if k in KNOWN else ''}: {'FIND' if rare(x, luck[k]) else 'not rare'}; own luck reaches it in {[sum(y >= x for y in v) for v in luck[k]]} of {ROUNDS}")
        for y in f[:3]:
            print("   ", line(k, data, y))


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["outline"]:
        {"outline": outline, "power": power, "test": test}[stage]()
