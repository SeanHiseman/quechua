"""Search every khipu for runs of amounts from the recitations. Run: python studies/recitation-search/search.py SENTENCES_CSV SCHEMA_DIR"""
import csv, json, math, random, re, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "studies/ur231-recitations"))
from compare import GOODS, texts


def read_khipus():
    out = defaultdict(list)
    for r in csv.DictReader(open(ROOT / "data/maestro_cuerdas.csv", encoding="utf-8-sig")):
        main = r["nivel"] == "0" and r["tipo"] == "p"
        out[r["kh_id"]].append((int(r["orden"]), main, r["grupo"], int(float(r["valor"] or 0))))
    return {k: [x[1:] for x in sorted(v)] for k, v in out.items()}


def readings(cords):
    groups = defaultdict(list)
    for main, group, v in cords:
        if main:
            groups[group].append(v)
    out = [("main cords", [v for g in groups.values() for v in g]), ("all cords", [v for _, _, v in cords]),
           ("group totals", [sum(g) for g in groups.values()])]
    out += [(f"position {i + 1}", [g[i] for g in groups.values() if len(g) > i]) for i in range(max(map(len, groups.values()), default=0))]
    return [(n, [v for v in s if v >= 10]) for n, s in out]


def read_texts(sentences, schemas):
    streams = {}
    for t, ss in texts(sentences).items():
        streams[t] = [int(x) for s in ss for x in re.findall(r"\d+", s)]
        goods = defaultdict(list)
        for s in ss:
            for m in re.finditer(r"(\d+)(\D{0,60})", s):
                hits = [(h.start(), g) for g, p in GOODS.items() if (h := re.search(r"\b(?:" + p + ")", m[2]))]
                if hits:
                    goods[min(hits)[1]].append(int(m[1]))
        streams.update({f"{t} {g}": v for g, v in goods.items()})
    for name in ("sacaca_1551_k22", "huaraz_1532_full_k7", "huaraz_1558_full_k7", "chucuito_1567_moiety_k5"):
        table = json.load(open(Path(schemas) / f"{name}.json", encoding="utf-8"))
        streams.update({f"{name} {c}": list(map(int, x)) for c, x in zip(table["column_names"], zip(*table["value_matrix"]))})
    return {t: s for t, v in streams.items() if len(s := [x for x in v if x >= 10]) > 1}


def runs(seq, index, weight):
    """Best-scoring run ending at each shared pair."""
    best = {}
    for i, v in enumerate(seq):
        for k in range(i + 1, min(i + 3, len(seq))):
            for t, a, b in index.get((v, seq[k]), ()):
                score, seen = best.get((i, t, a)) or (weight[v], (v,))
                if seq[k] not in seen:
                    score, seen = score + weight[seq[k]], seen + (seq[k],)
                if score > best.get((k, t, b), (0,))[0]:
                    best[k, t, b] = score, seen
    return best


def search(khipus, index, weight):
    """Best run for every khipu and text."""
    top = {}
    for khipu, cords in khipus.items():
        for name, seq in readings(cords):
            for way, s in (("forwards", seq), ("backwards", seq[::-1])):
                for (_, t, _), (score, seen) in runs(s, index, weight).items():
                    if score > top.get((khipu, t), (0,))[0]:
                        top[khipu, t] = score, seen, name, way
    return top


def kind(v):
    s = str(v)
    return len(s), len(s) - len(s.rstrip("0"))


def scramble(khipus, how, rng, pool):
    out = {}
    for k, cords in khipus.items():
        big = [v for _, _, v in cords if v >= 10]
        if how == "shuffled":
            rng.shuffle(big)
            new = iter(big)
            out[k] = [(m, g, next(new) if v >= 10 else v) for m, g, v in cords]
        else:
            swap = {v: rng.choice(pool[kind(v)]) for v in set(big)}
            out[k] = [(m, g, swap.get(v, v)) for m, g, v in cords]
    return out


def setup(paths):
    global KHIPUS, STREAMS, INDEX, WEIGHT, POOL
    KHIPUS, STREAMS = read_khipus(), read_texts(*paths)
    INDEX, POOL = defaultdict(list), defaultdict(list)
    for t, s in STREAMS.items():
        for a in range(len(s)):
            for b in range(a + 1, min(a + 4, len(s))):
                if s[a] != s[b]:
                    INDEX[s[a], s[b]].append((t, a, b))
    count = Counter(v for cords in KHIPUS.values() for _, _, v in cords if v >= 10)
    for v, n in count.items():
        POOL[kind(v)] += [v] * n
    said = Counter(v for t, s in STREAMS.items() if " " not in t for v in s)
    a, b = sum(count.values()), sum(said.values())
    shares = {v: (count[v] / a + said[v] / b) / 2 for v in set(count) | set(said)}
    WEIGHT = defaultdict(lambda: 5, {v: -math.log10(x) for v, x in shares.items()})


def null(job):
    how, seed = job
    top = search(scramble(KHIPUS, how, random.Random(f"{how}{seed}"), POOL), INDEX, WEIGHT)
    return max(x[0] for x in top.values()), sum(len(x[1]) >= 4 for x in top.values())


def planted(job):
    length, seed = job
    rng = random.Random(seed)
    whole = [s for t, s in sorted(STREAMS.items()) if " " not in t and len(s) >= length]
    s = rng.choices(whole, [len(s) for s in whole])[0]
    start = rng.randrange(len(s) - length + 1)
    copy = [v + rng.choice((-1, 1)) * 10 ** rng.randrange(len(str(v))) if rng.random() < 0.15 else v for v in s[start:start + length]]
    return max((x[0] for x in runs([v for v in copy if v >= 10], INDEX, WEIGHT).values()), default=0)


if __name__ == "__main__":
    setup(sys.argv[1:3])
    print("khipus", len(KHIPUS), "| amounts of 10 or more", sum(map(len, POOL.values())), "| text sequences", len(STREAMS))
    with Pool(10, setup, (sys.argv[1:3],)) as pool:
        nulls = {how: pool.map_async(null, [(how, i) for i in range(300)], 5) for how in ("look-alikes", "shuffled")}
        plants = {n: pool.map_async(planted, [(n, i) for i in range(1000)], 50) for n in (4, 6, 8, 12)}
        top = search(KHIPUS, INDEX, WEIGHT)
        best = max(x[0] for x in top.values())
        long = sum(len(x[1]) >= 4 for x in top.values())
        lines = []
        for how, job in nulls.items():
            scores, counts = zip(*job.get())
            lines.append(sorted(scores)[int(0.95 * len(scores))])
            print(f"{how}: best real score {best:.1f}, 95% line {lines[-1]:.1f}, p = {(1 + sum(x >= best for x in scores)) / (1 + len(scores)):.3f}"
                  f" | runs of four or more: {long} real, {sum(counts) / len(counts):.0f} scrambled, p = {(1 + sum(x >= long for x in counts)) / (1 + len(counts)):.3f}")
        for n, job in plants.items():
            print(f"planted runs of {n}: found {sum(x > max(lines) for x in job.get()) / 1000:.0%}")
    for (khipu, t), (score, seen, name, way) in sorted(top.items(), key=lambda x: -x[1][0])[:12]:
        print(f"  {score:.1f} {khipu} {name} {way} | {t} | {seen}")
