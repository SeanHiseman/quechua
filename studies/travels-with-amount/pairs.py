"""Find repeated runs of amounts (no colour or other cord feature is read). Run: python pairs.py"""
import csv, json, random, sys
from collections import Counter, defaultdict
from math import log2
from pathlib import Path

DATA = Path(__file__).resolve().parents[2]/"data"
MIN_LEN, MIN_DISTINCT = 5, 4


def load():
    """{khipu: [value of each main cord in order, None if broken]}"""
    rows = defaultdict(list)
    with (DATA/"maestro_cuerdas.csv").open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                v = None if r["terminacion"] in ("B", "R") else int(float(r["valor"] or 0))
                rows[r["kfg_id"] or r["kh_id"]].append((int(r["orden"]), v))
    return {k: [v for _, v in sorted(x)] for k, x in sorted(rows.items())}


def find(seqs, bits, floor):
    """runs of equal amounts: (score, khipu a, khipu b, [(i, j), ...]); within a khipu the two stretches do not overlap"""
    index = defaultdict(list)
    for k, s in seqs.items():
        for d in (1, -1):
            t = s[::d]
            for i in range(len(t)-2):
                g = tuple(t[i:i+3])
                if None not in g and len(set(g)) > 1:
                    index[g].append((k, d, i))
    seen, out = set(), []
    for places in index.values():
        for x, (a, da, i) in enumerate(places):
            if da != 1:
                continue
            for b, db, j in places[:x]+places[x+1:]:
                if (b < a) or (a == b and db == 1 and j <= i):
                    continue
                s, t = seqs[a], seqs[b][::db]
                p, q = i, j
                while p and q and s[p-1] is not None and s[p-1] == t[q-1]:
                    p, q = p-1, q-1
                if (a, b, db, p, q) in seen:
                    continue
                seen.add((a, b, db, p, q))
                n = 0
                while p+n < len(s) and q+n < len(t) and s[p+n] is not None and s[p+n] == t[q+n]:
                    n += 1
                run = s[p:p+n]
                if n < MIN_LEN or len(set(run)) < MIN_DISTINCT:
                    continue
                score = sum(bits[v] for m, v in enumerate(run) if v and (not m or v != run[m-1]))
                if score < floor:
                    continue
                js = [q+m if db == 1 else len(t)-1-q-m for m in range(n)]
                if a == b and set(js) & set(range(p, p+n)):
                    continue
                out.append((round(score, 1), a, b, [(p+m, js[m]) for m in range(n)]))
    return out


def shuffled(seqs, rng):
    """each khipu with its stretches of equal amounts put in random order"""
    out = {}
    for k, s in seqs.items():
        parts = []
        for v in s:
            if parts and parts[-1][0] == v:
                parts[-1].append(v)
            else:
                parts.append([v])
        rng.shuffle(parts)
        out[k] = [v for p in parts for v in p]
    return out


def keep(found):
    """best first; a cord of one khipu is matched at most once with each other khipu"""
    used, out = set(), []
    for score, a, b, pairs in sorted(found, reverse=True):
        cells = {(a, b, i) for i, _ in pairs} | {(b, a, j) for _, j in pairs}
        if not cells & used:
            used |= cells
            out.append((score, a, b, pairs))
    return out


if __name__ == "__main__":
    seqs = load()
    n = Counter(v for s in seqs.values() for v in s if v is not None)
    bits = {v: log2(sum(n.values())/c) for v, c in n.items()}
    rng = random.Random(20270102)
    chance = [[x[0] for x in keep(find(shuffled(seqs, rng), bits, 0))] for _ in range(20)]
    for floor in (20, 25, 30, 35, 40, 45, 50):
        print("score at least", floor, "runs by chance per shuffle", sum(x >= floor for c in chance for x in c)/20,
              " found", sum(x[0] >= floor for x in keep(find(seqs, bits, floor))), flush=True)
