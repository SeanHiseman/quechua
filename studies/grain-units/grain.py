"""Search every khipu for runs of recited amounts with fanegas doubled. Run: python studies/grain-units/grain.py SENTENCES_CSV SCHEMA_DIR STAGE..."""
import json, math, random, re, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path
from statistics import median

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "studies/ur231-recitations"), str(ROOT / "studies/recitation-search")]
import search as old
from compare import GOODS, texts

FANEGAS = re.compile(r"\.?\s+fanegas?\b(\s+(?:y\s+)?media\b)?")
OTHER_GRAIN = re.compile(r"\.?\s+(?:medias\s+fanegas|poch?chas?|pochas?|almud)")
# Figures in fanegas without the word after them, found by reading: (text, sentence, figure)
IMPLIED = {("m_05", 15, 10), ("m_05", 16, 6), ("m_07", 10, 400), ("m_19", 47, 10), ("m_59", 20, 20), ("m_65", 2, 50), ("m_68", 22, 150)}
AFTER = re.compile(r"\.?\s+fanegas?(?: y media| media| y \d+ almud(?:es)?)? de (\w+)")
BEFORE = re.compile(r"\b(ma[ií]z|quinua|papas?)(?: le di\w+| para el camino)?(?: \d+ cuentos?| un cuento y)? $")
TABLE, TABLE_GRAIN = "sacaca_1551_k22", ("maiz_fanegas", "chuno_fanegas")
RUNS = 300


def good_of(word):
    return next((g for g, p in GOODS.items() if re.match(p, word)), "papas" if word == "papa" else None)


def read_figures(sentences):
    """Each text as a list of (figure, grain?, half?, good, other grain unit?, sentence, old good)."""
    out = {}
    for t, ss in texts(sentences).items():
        out[t] = []
        for i, s in enumerate(ss, 1):
            for m in re.finditer(r"(\d+)(\D{0,60})", s):
                hits = [(h.start(), g) for g, p in GOODS.items() if (h := re.search(r"\b(?:" + p + ")", m[2]))]
                was = good = min(hits)[1] if hits else None
                unit, v = FANEGAS.match(s, m.end(1)), int(m[1])
                if unit:
                    after, before = AFTER.match(s, m.end(1)), BEFORE.search(s[:m.start()])
                    good = (after and good_of(after[1])) or (before and not after and good_of(before[1])) or good
                out[t].append((v, bool(unit) or (t, i, v) in IMPLIED, bool(unit and unit[1]), good, bool(OTHER_GRAIN.match(s, m.end(1))), i, was))
    return out


def stream(figures, chosen):
    """(number, converted?) for figures of 10 or more after doubling those at the chosen places."""
    out = [(2 * f[0] + (f[1] and f[2]), True) if i in chosen else (f[0], False) for i, f in enumerate(figures)]
    return [x for x in out if x[0] >= 10]


def by_good(figures):
    out = defaultdict(list)
    for i, f in enumerate(figures):
        if f[3]:
            out[f[3]].append(i)
    return out


def part(figures, places, chosen):
    return stream([figures[i] for i in places], {n for n, i in enumerate(places) if i in chosen})


def real_streams():
    out = {}
    for t, figs in FIGURES.items():
        grain = {i for i, f in enumerate(figs) if f[1]}
        out[t] = stream(figs, grain)
        out.update({f"{t} {g}": part(figs, places, grain) for g, places in by_good(figs).items()})
    for c, x in COLUMNS.items():
        out[f"{TABLE} {c}"] = [(v * (1 + (c in TABLE_GRAIN)), c in TABLE_GRAIN) for v in x if v * (1 + (c in TABLE_GRAIN)) >= 10]
    return out


def blocks(figs):
    """Lengths of unbroken stretches of grain figures. Figures below 5 drop out either way and are skipped."""
    out, n = [], 0
    for f in figs + [(5, False)]:
        if f[0] >= 5:
            if f[1]:
                n += 1
            elif n:
                out.append(n)
                n = 0
    return out


def free_stretches(figs, places):
    """Unbroken stretches of figures of 5 or more that are not grain."""
    out = [[]]
    for i in places:
        if figs[i][0] >= 5:
            if figs[i][1] or figs[i][4]:
                out.append([])
            else:
                out[-1].append(i)
    return [x for x in out if x]


def fake_streams(rng):
    """Double as many non-grain figures, in blocks of the same lengths, in the same texts and in as many lists of goods."""
    out, short = {}, 0
    for t, figs in FIGURES.items():
        chosen, free = set(), free_stretches(figs, range(len(figs)))
        for n in sorted(blocks(figs), reverse=True):
            spots = [(x, a) for x in free for a in range(len(x) - n + 1)]
            if not spots:
                short += n
                continue
            x, a = rng.choice(spots)
            chosen.update(x[a:a + n])
            free = [y for y in free if y is not x] + [y for y in (x[:a], x[a + n:]) if y]
        out[t] = stream(figs, chosen)
        lists = by_good(figs)
        need = sorted((n for p in lists.values() if (n := sum(figs[i][1] and figs[i][0] >= 5 for i in p)) > 1), reverse=True)
        spare = {g: q for g, p in lists.items() if len(q := [i for i in p if figs[i][0] >= 5 and not figs[i][1] and not figs[i][4]]) > 1}
        for n in need:
            if not spare:
                short += n
                continue
            g = rng.choice([g for g in spare if len(spare[g]) >= n] or [max(spare, key=lambda g: len(spare[g]))])
            a = rng.randrange(max(len(spare[g]) - n, 0) + 1)
            out[f"{t} {g}"] = part(figs, lists[g], set(spare.pop(g)[a:a + n]))
    for c in rng.sample([c for c, x in COLUMNS.items() if c not in TABLE_GRAIN and min(x) >= 5], len(TABLE_GRAIN)):
        out[f"{TABLE} {c}"] = [(2 * v, True) for v in COLUMNS[c]]
    return out, short


def index_of(streams, need=2):
    """Nearby pairs in sequences with enough converted figures, and the weight of each number."""
    index = defaultdict(list)
    for t, s in streams.items():
        if len({v for v, c in s if c}) >= need:
            for a in range(len(s)):
                for b in range(a + 1, min(a + 4, len(s))):
                    if s[a][0] != s[b][0]:
                        index[s[a][0], s[b][0]].append((t, a, b, s[a][1], s[b][1]))
    said = Counter(v for t, s in streams.items() if " " not in t for v, _ in s)
    a, b = sum(ON_CORDS.values()), sum(said.values())
    return index, defaultdict(lambda: 5, {v: -math.log10((ON_CORDS[v] / a + said[v] / b) / 2) for v in set(ON_CORDS) | set(said)})


def runs(seq, index, weight):
    """Best run ending at each shared pair, kept apart by how many different converted figures it holds (0, 1, 2 or more)."""
    best = {}
    for i, v in enumerate(seq):
        for k in range(i + 1, min(i + 3, len(seq))):
            w = seq[k]
            for t, a, b, ca, cb in index.get((v, w), ()):
                starts = [r for c in range(3) if (r := best.get((i, t, a, c)))] or [(weight[v], (v,), (v,) if ca else ())]
                for score, seen, conv in starts:
                    if w not in seen:
                        score, seen = score + weight[w], seen + (w,)
                    if cb and w not in conv:
                        conv += (w,)
                    key = k, t, b, min(len(conv), 2)
                    if score > best.get(key, (0,))[0]:
                        best[key] = score, seen, conv
    return best


def search(khipus, index, weight, need=2):
    top = {}
    for khipu, cords in khipus.items():
        for name, seq in old.readings(cords):
            for way, s in (("forwards", seq), ("backwards", seq[::-1])):
                for (_, t, _, c), (score, seen, conv) in runs(s, index, weight).items():
                    if c >= need and score > top.get((khipu, t), (0,))[0]:
                        top[khipu, t] = score, seen, conv, name, way
    return top


def setup(sentences, schemas):
    global KHIPUS, FIGURES, COLUMNS, ON_CORDS, POOL, STREAMS, INDEX, WEIGHT
    KHIPUS, FIGURES = old.read_khipus(), read_figures(sentences)
    table = json.load(open(Path(schemas) / f"{TABLE}.json", encoding="utf-8"))
    COLUMNS = {c: list(map(int, x)) for c, x in zip(table["column_names"], zip(*table["value_matrix"]))}
    ON_CORDS, POOL = Counter(v for cords in KHIPUS.values() for _, _, v in cords if v >= 10), defaultdict(list)
    for v, n in ON_CORDS.items():
        POOL[old.kind(v)] += [v] * n
    STREAMS = real_streams()
    INDEX, WEIGHT = index_of(STREAMS)


def luck(job):
    """Best score and number of runs of four or more: scrambled khipus, or real khipus and a fake conversion."""
    how, seed = job
    rng = random.Random(f"{how}{seed}")
    if how == "fake conversions":
        top = search(KHIPUS, *index_of(fake_streams(rng)[0]))
    else:
        top = search(old.scramble(KHIPUS, how, rng, POOL), INDEX, WEIGHT)
    return max((x[0] for x in top.values()), default=0), sum(len(x[1]) >= 4 for x in top.values())


def planted(job):
    """Score of a converted stretch of a text with 15% of its figures misread, as in the earlier study."""
    length, seed = job
    rng = random.Random(seed)
    spots = [(t, a) for t, s in sorted(STREAMS.items()) if " " not in t for a in range(len(s) - length + 1) if len({v for v, c in s[a:a + length] if c}) >= 2]
    t, a = rng.choice(spots)
    copy = [v + rng.choice((-1, 1)) * 10 ** rng.randrange(len(str(v))) if rng.random() < 0.15 else v for v, _ in STREAMS[t][a:a + length]]
    return max((x[0] for k, x in runs([v for v in copy if v >= 10], INDEX, WEIGHT).items() if k[3] == 2), default=0)


def check(paths):
    """Repeat the earlier search with this code, and audit the grain figures."""
    plain = {t: [(v, False) for v in s] for t, s in old.read_texts(*paths).items()}
    top = search(KHIPUS, *index_of(plain, 0), 0)
    print("earlier search repeated:", sum(ON_CORDS.values()), "amounts,", sum(len(s) for t, s in plain.items() if " " not in t), "text figures, best %.1f" % max(x[0] for x in top.values()))
    figs = [(t, f) for t, x in FIGURES.items() for f in x]
    grain = [(t, f) for t, f in figs if f[1]]
    print("grain figures", len(grain), "in", len({t for t, _ in grain}), "texts |", len(IMPLIED), "implied |", sum(f[2] for _, f in grain), "with a half |",
          sum(f[0] >= 5 for _, f in grain), "reach 10 |", dict(Counter(t for t, _ in grain)))
    print("good corrected:", sum(f[3] != f[6] and f[6] is not None for _, f in grain), "wrong,", sum(f[3] != f[6] and f[6] is None for _, f in grain), "missing")
    spare = [f[0] for t, f in figs if f[0] >= 5 and not f[1] and not f[4] and t in {t for t, _ in grain}]
    print("median grain figure", median(f[0] for _, f in grain if f[0] >= 5), "| other figures in these texts", median(spare))
    pairs = lambda s: sum(a[3] and a[4] for x in index_of(s)[0].values() for a in x)
    fakes = [fake_streams(random.Random(i)) for i in range(30)]
    count = lambda s: sum(c for t, x in s.items() if " " not in t for _, c in x)
    print("converted figures: real", count(STREAMS), "fake", median(count(s) for s, _ in fakes), "| nearby converted pairs: real", pairs(STREAMS),
          "fake", median(pairs(s) for s, _ in fakes), "| blocks or lists that did not fit", max(n for _, n in fakes))


if __name__ == "__main__":
    paths, stages = sys.argv[1:3], sys.argv[3:]
    setup(*paths)
    if "check" in stages:
        check(paths)
    if "luck" in stages:
        with Pool(10, setup, paths) as pool:
            scores = {how: pool.map_async(luck, [(how, i) for i in range(RUNS)], 5) for how in ("look-alikes", "shuffled", "fake conversions")}
            plants = {n: pool.map_async(planted, [(n, i) for i in range(1000)], 50) for n in (4, 6, 8, 12)}
            scores, plants = {h: list(zip(*x.get())) for h, x in scores.items()}, {n: x.get() for n, x in plants.items()}
        lines = {h: sorted(x[0])[int(0.95 * RUNS)] for h, x in scores.items()}
        print("95% lines:", ", ".join(f"{h} {x:.1f}" for h, x in lines.items()))
        for n, x in plants.items():
            print(f"planted runs of {n}: found {sum(s > max(lines.values()) for s in x) / len(x):.0%}")
    if "real" in stages:
        top = search(KHIPUS, INDEX, WEIGHT)
        best, long = max(x[0] for x in top.values()), sum(len(x[1]) >= 4 for x in top.values())
        for h, (s, n) in scores.items():
            print(f"{h}: best real score {best:.1f}, 95% line {lines[h]:.1f}, p = {(1 + sum(x >= best for x in s)) / (1 + RUNS):.3f}"
                  f" | runs of four or more: {long} real, {sum(n) / RUNS:.0f} by luck, p = {(1 + sum(x >= long for x in n)) / (1 + RUNS):.3f}")
        for (khipu, t), (score, seen, conv, name, way) in sorted(top.items(), key=lambda x: -x[1][0])[:12]:
            print(f"  {score:.1f} {khipu} {name} {way} | {t} | {seen} converted {conv}")
    # >>> Added after the result
    if "after" in stages:
        label = {t: "Quechua" if t in ("m_05", "m_07", "m_08", "m_09", "m_10", "m_11", "m_59") else "Aymara" for t in FIGURES}
        big = ("m_07", "m_11")
        for n in (8, 12):
            for name, group in (("m_07 and m_11", big), ("other 16 texts", set(FIGURES) - set(big)), ("Quechua label", {t for t in FIGURES if label[t] == "Quechua"}), ("Aymara label", {t for t in FIGURES if label[t] == "Aymara"})):
                spots = [(t, a) for t, s in sorted(STREAMS.items()) if t in group for a in range(len(s) - n + 1) if len({v for v, c in s[a:a + n] if c}) >= 2]
                hits = 0
                for i in range(1000):
                    rng = random.Random(i)
                    t, a = rng.choice(spots)
                    copy = [v + rng.choice((-1, 1)) * 10 ** rng.randrange(len(str(v))) if rng.random() < 0.15 else v for v, _ in STREAMS[t][a:a + n]]
                    hits += max((x[0] for k, x in runs([v for v in copy if v >= 10], INDEX, WEIGHT).items() if k[3] == 2), default=0) > 11.6
                print(f"planted runs of {n}, {name}: {len(spots)} places, found {hits / 1000:.0%}")
        top = search(KHIPUS, INDEX, WEIGHT)
        for name in ("Quechua", "Aymara"):
            print(name, "label, best score %.1f" % max(x[0] for (_, t), x in top.items() if label.get(t[:4], "Aymara") == name))
        for khipu, reading, way, a, b, t, c, d in (("KH0529", "main cords", 1, 26, 33, "m_59", 23, 36), ("KH0079", "group totals", -1, 37, 40, "m_69", 16, 22), ("KH0567", "all cords", -1, 0, 4, "m_69", 11, 19)):
            x, y = dict(old.readings(KHIPUS[khipu]))[reading][::way], [v for v, _ in STREAMS[t]]
            sides = [(x[max(0, a - 5):a], y[c - 5:c]), (x[b + 1:b + 6], y[d + 1:d + 6])]
            print(khipu, x[a:b + 1], "|", t, y[c:d + 1], "| cords and figures before, after:", sides, "| agree", sum((Counter(p) & Counter(q)).total() for p, q in sides))
    # <<<
