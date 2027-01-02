"""Do first-cord colours on the six Santa khipus behave like the first names in the 1670 census?

python studies/santa-names/names.py power        cord side only, no names needed
python studies/santa-names/names.py test CSV     CSV columns: lineage, name (see RULES.md)
"""
import csv, random, re, sqlite3, sys, unicodedata
from collections import Counter, defaultdict
from itertools import combinations
from multiprocessing import Pool
from pathlib import Path

DB = Path(__file__).resolve().parents[2] / "data" / "khipu.db"
SIZES = {"namus": 18, "corongo": 23, "cuyuchin": 9, "cusca": 7, "guauyan": 41, "ucore": 32}
RECTO = {"Medrano and Urton 2018": {"namus", "cuyuchin", "ucore"},
         "FitzPatrick 2024": {"corongo", "cusca", "ucore"}}
SAME = {"joan": "juan", "ju": "juan", "phelipe": "felipe", "joseph": "jose", "josef": "jose",
        "xpoval": "cristobal", "christobal": "cristobal", "augustin": "agustin",
        "lorenco": "lorenzo", "matheo": "mateo", "thomas": "tomas", "ygnacio": "ignacio",
        "mathias": "matias", "geronimo": "jeronimo", "estevan": "esteban", "anton": "antonio"}


def colour(text):
    """Ignore the order of colours within a mixture. Keep mottled (:) and barber-pole (-) apart."""
    parts = []
    for part in text.split("/"):
        for op in ":-":
            if op in part:
                part = op.join(sorted(part.split(op)))
        parts.append(part)
    return "/".join(parts)


def load():
    db = sqlite3.connect(f"file:{DB.as_posix()}?mode=ro", uri=True)
    colours = defaultdict(list)
    for cord, full in db.execute("select CORD_ID, FULL_COLOR from ascher_cord_color order by CORD_ID, RANGE_BEG"):
        colours[cord].append(full or "?")
    khipus = defaultdict(list)
    for ur, cord, attach, cluster in db.execute(
            "select k.INVESTIGATOR_NUM, c.CORD_ID, c.ATTACHMENT_TYPE, cc.ORDINAL from cord c"
            " join khipu_main k on k.KHIPU_ID = c.KHIPU_ID"
            " left join cord_cluster cc on cc.CLUSTER_ID = c.CLUSTER_ID"
            " where c.CORD_LEVEL = 1 order by k.KHIPU_ID, c.CORD_ORDINAL"):
        khipus[ur].append((colour("/".join(colours[cord])), attach, cluster))
    return khipus


def first_cords(khipus):
    """The 133 published groups. Returns (khipu, colour, recto) for each first cord."""
    out = []
    for ur in ("UR087", "UR088", "UR089", "UR090", "UR091", "UR092"):
        rows = khipus[ur]
        if ur == "UR090":  # published note 9: skip cords 31 and 38, treat 57-66 as one group
            starts = [0, 6, 12, 18, 24, 31, 38, 44, 50, 56, 66, 72, 78, 84, 90, 96, 102]
        else:
            size = Counter(r[2] for r in rows)
            keep = [i for i, r in enumerate(rows) if size[r[2]] >= 6]
            starts = keep[::6]
        out += [(ur, rows[i][0], rows[i][1] != "V") for i in starts]  # the one unread knot (UR092) is published as recto
    assert len(out) == 133
    return out


def assign(cost):
    """Smallest total cost of a one-to-one assignment (Hungarian method, square matrix)."""
    n = len(cost)
    u, v, match = [0] * (n + 1), [0] * (n + 1), [0] * (n + 1)
    for i in range(1, n + 1):
        match[0], j0, low, way, used = i, 0, [1e9] * (n + 1), [0] * (n + 1), [False] * (n + 1)
        while True:
            used[j0], i0, delta, j1 = True, match[j0], 1e9, 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < low[j]:
                        low[j], way[j] = cur, j0
                    if low[j] < delta:
                        delta, j1 = low[j], j
            for j in range(n + 1):
                if used[j]:
                    u[match[j]] += delta
                    v[j] -= delta
                else:
                    low[j] -= delta
            j0 = j1
            if match[j0] == 0:
                break
        while j0:
            match[j0] = match[way[j0]]
            j0 = way[j0]
    return -v[0]


def table(items):
    t = defaultdict(lambda: [0, 0])
    for label, recto in items:
        t[label][0 if recto else 1] += 1
    return list(t.values())


def misfit(cords, people):
    """Groups left unexplained when each colour is given its best single name, halves kept apart."""
    a, b = table(cords), table(people)
    n = max(len(a), len(b))
    a += [[0, 0]] * (n - len(a))
    b += [[0, 0]] * (n - len(b))
    return assign([[abs(x[0] - y[0]) + abs(x[1] - y[1]) for y in b] for x in a])


def halves_test(cords, names, rectos, shuffles, rng):
    """names[i] belongs to person i. rectos lists, per split, whether person i is in the recto half."""
    best = lambda ns: min(misfit(cords, zip(ns, r)) for r in rectos)
    seen, names = best(names), list(names)
    null = []
    for _ in range(shuffles):
        rng.shuffle(names)
        null.append(best(names))
    return seen, sum(null) / shuffles, (1 + sum(x <= seen for x in null)) / (1 + shuffles)


def profile_gap(labels_a, labels_b):
    a, b = (sorted(Counter(x).values(), reverse=True) for x in (labels_a, labels_b))
    n = max(len(a), len(b))
    return sum(abs(x - y) for x, y in zip(a + [0] * (n - len(a)), b + [0] * (n - len(b))))


def other_khipus(khipus):
    """First 133 colour changes on every other khipu that has that many."""
    out = {}
    for ur, rows in khipus.items():
        heads = [r[0] for i, r in enumerate(rows) if i == 0 or r[0] != rows[i - 1][0]]
        if len(heads) >= 133 and ur not in {"UR087", "UR088", "UR089", "UR090", "UR091", "UR092"}:
            out[ur] = heads[:133]
    return out


def simulate(job):
    """Invent a census in which colour really is the first name, garble a share of it, then test."""
    cords, noise, seed = job
    rng = random.Random(seed)
    people = rng.sample(cords, 130)
    names = [p[0] for p in people]
    pool = list(names)
    names = [rng.choice(pool) if rng.random() < noise else n for n in names]
    return halves_test(cords, names, [[p[1] for p in people]], 99, rng)[2] <= 0.05


def plain(name):
    word = unicodedata.normalize("NFD", name.strip().lower()).split()[0]
    word = re.sub(r"[^a-z]", "", word)
    return SAME.get(word, word)


def main():
    khipus = load()
    first = first_cords(khipus)
    cords = [(c, r) for _, c, r in first]
    count = Counter(c for c, _ in cords)
    print("groups", len(cords), "recto", sum(r for _, r in cords), "colours", len(count),
          "used once", sum(v == 1 for v in count.values()))
    others = other_khipus(khipus)
    print("other khipus with 133 colour changes:", len(others))
    if sys.argv[1] == "power":
        with Pool() as pool:
            for noise in (0, 0.1, 0.2, 0.3, 0.5, 1):
                hits = pool.map(simulate, [(cords, noise, s) for s in range(120)])
                print(f"names garbled {noise:.0%}: link detected in {sum(hits) / len(hits):.0%} of 120 invented censuses")
        return
    rows = list(csv.DictReader(open(sys.argv[2], encoding="utf-8-sig")))
    lineages = [r["lineage"].strip().lower() for r in rows]
    names = [plain(r["name"]) for r in rows]
    assert Counter(lineages) == SIZES, Counter(lineages)
    freq = Counter(names)
    print("people", len(names), "first names", len(freq), "used once", sum(v == 1 for v in freq.values()), "(published 30 and 14)")
    rng = random.Random(1670)
    rectos = [[l in half for l in lineages] for half in RECTO.values()]
    print("TEST 1 best of both splits: misfit %d, shuffled mean %.1f, p = %.4f" % halves_test(cords, names, rectos, 1999, rng))
    for label, r in zip(RECTO, rectos):
        print("   ", label, "misfit %d, shuffled mean %.1f, p = %.4f" % halves_test(cords, names, [r], 999, rng))
    halves = [[l in half for l in lineages] for half in combinations(SIZES, 3)]
    print("    any 3+3 split: misfit %d, shuffled mean %.1f, p = %.4f" % halves_test(cords, names, halves, 299, rng))
    pure = [(c, r) for ur, c, r in first if ur != "UR090"]
    print("    without UR090: misfit %d, shuffled mean %.1f, p = %.4f" % halves_test(pure, names, rectos, 999, rng))
    santa = profile_gap([c for c, _ in cords], names)
    gaps = sorted((profile_gap(h, names), ur) for ur, h in others.items())
    print("TEST 2 profile gap: Santa", santa, "| other khipus as close or closer:", sum(g <= santa for g, _ in gaps), "of", len(gaps), gaps[:8])


if __name__ == "__main__":
    main()
