"""Compare UR231's form with recited lists. Run: python studies/ur231-recitations/compare.py SENTENCES_CSV SCHEMA_DIR"""
import csv, json, math, random, re, sqlite3, sys
from collections import Counter, defaultdict
from multiprocessing import Pool
from pathlib import Path
from statistics import median

DB = Path(__file__).resolve().parents[2] / "data/khipu.db"
STARTS = [3, 16, 28, 42, 56, 70]
GOODS = dict(maiz="ma[ií]z", quinua="qu[ií]nua", papas="papas", chuno="chuño", carneros="carneros?|ovejas?", corderos="corderos?",
             ropa="ropa|vestidos?|camisetas?", mantas="mantas|frazadas?", ollas="ollas?|vasijas|cántaros|chamelicos?|porongos",
             ojotas="ojotas|alpargat[ae]s", perdices="perdices", pescado="pescados?", lena="leña", carbon="carb[oó]n", paja="paja",
             hierba="hierba|yerba", sogas="sogas?|sobrecargas", gallinas="gallinas|aves", huevos="huevos", sal=r"sal\b",
             plata="pesos", indios="indios?|indias?|varones", chicha="chicha", costales="costales", jaquimas="j[aá]quimas")


def khipu():
    db = sqlite3.connect(DB.as_uri() + "?mode=ro", uri=True)
    value, groups = Counter(), defaultdict(list)
    for cord, v in db.execute("select CORD_ID, KNOT_VALUE_TYPE from knot"):
        value[cord] += int(float(v or 0))
    for g, cord in db.execute("select cc.ORDINAL, c.CORD_ID from cord c join cord_cluster cc using(CLUSTER_ID) join khipu_main m on m.KHIPU_ID = c.KHIPU_ID"
                              " where OKR_NUM = 'KH0468' and CORD_LEVEL = 1 order by 1, CORD_ORDINAL"):
        groups[g].append(value[cord])
    return groups


def texts(path):
    out = defaultdict(list)
    for r in csv.DictReader(open(path, encoding="utf-8-sig")):
        if r["text_language"] == "spanish":
            out[r["text_id"]].append(r["text"])
    return out


def recited_list(sentences):
    """Median amount per good, in the text's usual order."""
    lists = [[]]
    for s in sentences:
        for m in re.finditer(r"(\d+)(\D{0,60})", s):
            hits = [(h.start(), g) for g, p in GOODS.items() if (h := re.search(r"\b(?:" + p + ")", m[2]))]
            if hits and "cuento" not in m[2] and int(m[1]):
                good = min(hits)[1]
                if good in dict(lists[-1]):
                    lists.append([])
                lists[-1].append((good, int(m[1])))
    lists = [x for x in lists if len(x) >= 5]
    before, amounts = Counter(), defaultdict(list)
    for x in lists:
        for i, (g, v) in enumerate(x):
            amounts[g].append(v)
            for h, _ in x[i + 1:]:
                before[g, h] += 1
    keep = [g for g in amounts if len(amounts[g]) >= 3]
    keep.sort(key=lambda g: -sum((before[g, h] > before[h, g]) - (before[g, h] < before[h, g]) for h in keep))
    return len(lists), [(g, median(amounts[g])) for g in keep]


def fit(profile, items):
    """Smallest possible spread of log ratios when slots take items in order, any start, either direction."""
    best = (99, None)
    k = len(profile)
    for way in (1, -1):
        for start in range(k):
            p = [profile[(start + way * i) % k] for i in range(k)]
            d = [[a - b for b in items] for a in p]
            for low in sorted({x for row in d for x in row}):
                reach = [(x, (j,)) if x >= low else (99, ()) for j, x in enumerate(d[0])]
                for row in d[1:]:
                    new, top = [], (99, ())
                    for j, x in enumerate(row):
                        new.append((max(top[0], x), top[1] + (j,)) if x >= low and top[0] < 99 else (99, ()))
                        top = min(top, reach[j])
                    reach = new
                end = min(reach)
                if end[0] - low < best[0]:
                    best = (end[0] - low, (way, start, end[1]))
    return best


def p_value(profile, items, draws, rng):
    seen, (lo, hi) = fit(profile, items), (min(profile), max(profile))
    worse = 0
    for _ in range(draws):
        fake = [lo, hi] + [rng.uniform(lo, hi) for _ in range(len(profile) - 2)]
        rng.shuffle(fake)
        worse += fit(fake, items)[0] <= seen[0] + 1e-9
    return seen, (1 + worse) / (1 + draws)


def planted(job):
    items, seed = job
    rng = random.Random(seed)
    pick = sorted(rng.sample(range(len(items)), 5))
    return p_value([items[i] + rng.gauss(0, 0.1) for i in pick], items, 59, rng)[1] < 0.05


def real(job):
    return p_value(*job, random.Random(231))


def runs(sequences, index, stream):
    """Longest run of identical consecutive numbers between any sequence and any text."""
    best = (0, None)
    for name, seq in sequences:
        for way in (seq, seq[::-1]):
            for i in range(len(way) - 1):
                for t, j in index.get((way[i], way[i + 1]), ()):
                    n = 2
                    while i + n < len(way) and j + n < len(stream[t]) and way[i + n] == stream[t][j + n]:
                        n += 1
                    if n > best[0] and len({x for x in way[i:i + n] if x >= 20}) >= 2:
                        best = (n, (name, t, way[i:i + n]))
    return best


def number_test(job):
    seed, sequences, index, stream = job
    rng, out = random.Random(seed), []
    for _ in range(50):
        out.append(runs([(n, rng.sample(s, len(s))) for n, s in sequences], index, stream)[0])
    return out


if __name__ == "__main__":
    groups, book = khipu(), texts(sys.argv[1])
    slot = {s: [sum(groups[a + s]) for a in STARTS if a + s in groups] for s in range(-3, 11)}
    filled = [-3, -2, 0, 1, 3]
    slot[-2][0] = sum(groups[2])  # section 1 is one group short here, so its second group stands in this slot
    profile = [math.log10(median(v for v in slot[s] if v)) for s in filled]
    print("UR231 median totals", {s: median(v for v in slot[s] if v) for s in filled})

    lists = {}
    for name in ("sacaca_1551_k22", "huaraz_1532_full_k7", "huaraz_1558_full_k7", "chucuito_1567_moiety_k5"):
        t = json.load(open(Path(sys.argv[2]) / f"{name}.json", encoding="utf-8"))
        lists[name] = [(c, median(x)) for c, x in zip(t["column_names"], zip(*t["value_matrix"]))]
    for name, sentences in sorted(book.items()):
        n, items = recited_list(sentences)
        if n >= 3 and name not in {"m_14", "m_15", "m_16", "m_60", "m_63", "m_23", "m_24", "m_25", "m_26"}:
            lists[name] = items
            print(name, "lists of five or more:", n, items)
    logs = {n: [math.log10(v) for _, v in x] for n, x in lists.items() if len(x) >= 5}
    stream = {t: [int(x) for s in ss for x in re.findall(r"\d+", s)] for t, ss in book.items()}
    index = defaultdict(list)
    for t, s in stream.items():
        for j in range(len(s) - 1):
            index[s[j], s[j + 1]].append((t, j))
    sequences = [(f"group {g}", [v for v in x if v]) for g, x in groups.items()]
    sequences += [(f"slot {s} cord {c + 1}", [groups[a + s][c] for a in STARTS if a + s in groups and c < len(groups[a + s]) and groups[a + s][c]])
                  for s in filled for c in range(12)]
    sequences += [("group totals", [sum(x) for x in groups.values() if sum(x)])] + [(f"slot {s} totals", [v for v in slot[s] if v]) for s in filled]
    sequences = [(n, s) for n, s in sequences if len(s) > 1]

    with Pool() as pool:
        tested = pool.map_async(real, [(profile, x, 999) for x in logs.values()], 1)
        found = {n: pool.map_async(planted, [(x, i) for i in range(60)], 1) for n, x in logs.items()}
        null = pool.map_async(number_test, [(i, sequences, dict(index), stream) for i in range(20)], 1)
        print("\nTEST 1")
        for (name, x), ((score, way), p) in zip(logs.items(), tested.get()):
            hits = found[name].get()
            names = [lists[name][j][0] for j in way[2]]
            print(f"  {name}: {len(x)} items, worst proportion off by x{10 ** score:.2f}, p = {p:.3f} (x{len(logs)} = {min(1, p * len(logs)):.2f});"
                  f" planted lists found {sum(hits) / len(hits):.0%}; best {names}")
        n, where = runs(sequences, index, stream)
        shuffled = [x for part in null.get() for x in part]
        print("\nTEST 3 figures in texts", sum(map(len, stream.values())), "| UR231 sequences", len(sequences))
        print("  longest run", n, where, "| shuffled runs", dict(Counter(shuffled)), "p = %.4f" % ((1 + sum(x >= n for x in shuffled)) / (1 + len(shuffled))))
