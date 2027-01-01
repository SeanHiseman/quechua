"""UR190 section by section, and its two neighbours UR191 and UR192. Run: python studies/ur190-sections/sections.py train|test"""
import csv
import random
import sys
from collections import defaultdict
from itertools import combinations, permutations
from pathlib import Path

DATA = Path(__file__).resolve().parents[2] / "data/maestro_cuerdas.csv"
START = {26: 32, 128: 134, 160: 170, 194: 204, 229: 239, 265: 275, 301: 311, 337: 347, 365: 375}     # section: pendant at place 11
END = {26: 45, 128: 159, 160: 193, 194: 228, 229: 264, 265: 300, 301: 336, 337: 364, 365: 395}
TRAIN, TEST = (26, 128, 160, 194, 229), (265, 301, 337, 365)
SIZES = (3, 2, 3, 2, 4, 4, 4, 4)                                # blocks of places 11 to 36, read from the first five sections
MARKED = {"UR191": [(7, 8, 9)], "UR192": [(12, 13, 14), (46, 47, 48)]}     # two neighbours with side cords and the cord after them


def load(k):
    """{pendant number: (number, broken)}; numbers on broken cords are kept as read."""
    with DATA.open(encoding="utf-8-sig") as f:
        return {int(r["cuerda"][1:]): (int(float(r["valor"] or 0)), r["terminacion"] == "B") for r in csv.DictReader(f)
                if r["kfg_id"] == k and r["nivel"] == "0" and r["tipo"] == "p"}


UR190 = load("UR190")


def block(section, first, size):
    """Numbers at places first ... first+size-1 of a section, or None where the section is shorter."""
    ps = [START[section]-11+first+i for i in range(size)]
    return [UR190[p][0] for p in ps] if ps[0] >= section and ps[-1] <= END[section] else None


def even(sections, sizes):
    """Blocks whose cords differ by at most 1 and are not all empty."""
    hits, first = 0, 11
    for n in sizes:
        for s in sections:
            x = block(s, first, n)
            hits += bool(x) and max(x) > 0 and max(x)-min(x) <= 1
        first += n
    return hits


def boundaries(sections):
    """The same blocks in every other order, for all sections at once."""
    real, orders = even(sections, SIZES), set(permutations(SIZES))
    fake = [even(sections, o) for o in orders]
    print(f"even blocks {real}; {len(orders)} orders of the blocks give {sum(fake)/len(fake):.1f} on average, at most {max(fake)}; as many or more in {sum(f >= real for f in fake)/len(fake):.4f}")


def show(sections):
    for s in sections:
        first, out = 1, []
        for n in (4, 6)+SIZES:
            x = [UR190.get(START[s]-11+first+i) if s <= START[s]-11+first+i <= END[s] else None for i in range(n)]
            out.append(" ".join("." if c is None else f"{c[0]}{'~' if c[1] else ''}" for c in x))
            first += n
        print(f"  p{s:<4}", " | ".join(out))


def train():
    show(TRAIN)
    boundaries(TRAIN)


def ranks(v):
    return [sum(b < a for b in v)+(sum(b == a for b in v)-1)/2 for a in v]


def corr(x, y):
    a, b = ranks(x), ranks(y)
    ma, mb = sum(a)/len(a), sum(b)/len(b)
    d = (sum((p-ma)**2 for p in a)*sum((q-mb)**2 for q in b))**.5
    return sum((p-ma)*(q-mb) for p, q in zip(a, b))/d if d else 0


def totals():
    """Do the totals of the blocks move together over the sections? Best of all pairs against sections exchanged within each block."""
    names, tot, first = ("1-4", "5-10", "11-13", "14-15", "16-18", "19-20", "21-24", "25-28", "29-32", "33-36"), {}, 1
    for name, n in zip(names, (4, 6)+SIZES):
        tot[name] = {s: sum(x) for s in START for x in [block(s, first, n)] if x}
        first += n
    pairs = [(a, b, sorted(set(tot[a]) & set(tot[b]))) for a, b in combinations(names, 2) if len(set(tot[a]) & set(tot[b])) >= 6]
    score = lambda t: {(a, b): abs(corr([t[a][s] for s in ss], [t[b][s] for s in ss]))*(len(ss)-1)**.5 for a, b, ss in pairs}
    real, rng, luck = score(tot), random.Random(1), []
    for _ in range(3000):
        luck.append(score({a: dict(zip(v, rng.sample(list(v.values()), len(v)))) for a, v in tot.items()}))
    best = [max(x.values()) for x in luck]
    for (a, b), v in sorted(real.items(), key=lambda q: -q[1])[:4]:
        ss = next(q[2] for q in pairs if q[:2] == (a, b))
        print(f"  {a} and {b}: {[(tot[a][s], tot[b][s]) for s in ss]} rank correlation {corr([tot[a][s] for s in ss], [tot[b][s] for s in ss]):.2f}, p for the best of {len(pairs)} pairs {(1+sum(x >= v-1e-9 for x in best))/3001:.3f}")
    small = [q for q in real if q[0] in ("1-4", "5-10") and q[1] in ("11-13", "16-18")]
    v = max(real[q] for q in small)
    print(f"  small cords against the two shared totals, best of {len(small)}: p {(1+sum(max(x[q] for q in small) >= v-1e-9 for x in luck))/3001:.3f}")


def neighbours():
    """The marked threes on UR191 and UR192: is their sum a full ten?"""
    hits, chance = [], []
    for k, threes in MARKED.items():
        v = load(k)
        rest = [sum(v[p+i][0] for i in range(3)) for p in v if p+2 in v and not any(set(range(p, p+3)) & set(t) for t in threes)]
        rest = [x for x in rest if x > 0]
        base = (1+sum(x % 10 == 0 for x in rest))/(2+len(rest))
        for t in threes:
            x = [v[p] for p in t]
            s = sum(a for a, _ in x)
            hits.append(s > 0 and s % 10 == 0)
            chance.append(max(.1, base))
            print(f"  {k} p{t[0]}-p{t[-1]}: {' '.join(f'{a}{chr(126) if b else str()}' for a, b in x)} = {s}; other threes there that are full tens {base:.2f}")
    d = [1.0]
    for p in chance:
        d = [(d[i] if i < len(d) else 0)*(1-p)+(d[i-1]*p if i else 0) for i in range(len(d)+1)]
    print(f"  full tens {sum(hits)} of {len(hits)}, p {sum(d[sum(hits):]):.4f}")


def test():
    show(TEST)
    boundaries(TEST)
    totals()
    neighbours()


if __name__ == "__main__":
    for stage in sys.argv[1:] or ["train"]:
        {"train": train, "test": test}[stage]()
