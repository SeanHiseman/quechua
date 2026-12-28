"""Reproduce the colour search and conditional restorations in README.md."""
import csv
import re
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

HERE = Path(__file__).resolve().parent
DB = HERE.parents[1] / "data/khipu.db"
MASTER = HERE.parents[1] / "data/maestro_cuerdas.csv"
# The original research collection keeps both files in extracted archives.
if not DB.exists() and not MASTER.exists():
    data = HERE.parents[2] / "datasets"
    DB = next((data / "open-khipu-repository-2.1.0").rglob(DB.name), DB)
    MASTER = next((data / "what-the-khipus-add-up-to-689").rglob(MASTER.name), MASTER)
ANCHORS = {("KH0159", 4), ("KH0165", 1), ("KH0165", 2)}


def okr_groups(db):
    # Keep undecodable cords in their groups so exclusions never shorten a row.
    groups = defaultdict(list)
    for kh, cluster, g, pos, j, colour, end, value in db.execute("""
        SELECT m.okr_num, c.cluster_id, g.ordinal, c.cord_ordinal, c.cluster_ordinal,
               CASE WHEN count(a.color_id)=1 THEN a.full_color END, c.termination, v.total
        FROM cord c JOIN khipu_main m USING(khipu_id)
        JOIN cord_cluster g ON g.cluster_id=c.cluster_id AND g.khipu_id=c.khipu_id
        LEFT JOIN ascher_cord_color a ON a.cord_id=c.cord_id
             AND a.khipu_id=c.khipu_id AND a.pcord_flag=0
        LEFT JOIN (SELECT cord_id, sum(knot_value_type) total FROM knot GROUP BY cord_id) v
             ON v.cord_id=c.cord_id
        WHERE c.cord_level=1 GROUP BY c.cord_id ORDER BY m.okr_num, c.cord_ordinal
    """):
        groups[kh, cluster, g].append((pos, j, colour, end, value))
    for (kh, _, g), row in groups.items():
        if all(p == row[0][0] + i - 1 and j == i for i, (p, j, *_) in enumerate(row, 1)):
            _, _, colours, ends, values = zip(*row)
            yield kh, g, colours, any(t in ("B", "C") for t in ends), values


def master_groups():
    groups = defaultdict(list)
    with MASTER.open(encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            if r["nivel"] == "0" and r["tipo"] == "p":
                v = r["valor"]
                value = int(float(v)) if re.fullmatch(r"\d+(?:\.0+)?", v) else None
                groups[r["kh_id"], r["grupo"]].append((r["color"], r["terminacion"], value))
    for (kh, g), row in groups.items():
        if len(row) in (4, 5):
            colours, ends, values = zip(*row)
            yield kh, g, colours, any(t in ("B", "C") for t in ends), values


def rules(row):
    for i, mix in enumerate(row):
        if len(mix) != 2 or mix[0] == mix[1]:
            continue
        for j, k in combinations(range(len(row)), 2):
            if len(row[j]) == len(row[k]) == 1 and tuple(sorted(row[j] + row[k])) == mix:
                yield i+1, j+1, k+1


def decode(row, operators):
    codes = [(c or "").replace(" ", "") for c in row]
    if all(re.fullmatch(f"[A-Z0-9]+(?:[{operators}][A-Z0-9]+)*", c) for c in codes):
        return tuple(tuple(sorted(re.split(f"[{operators}]", c))) for c in codes)


def four_cords(label, groups, operators=":"):
    marked, positive, ranked, clean = {}, set(), set(), set()
    readable = set()
    arrangements = Counter()
    for kh, g, row, damaged, values in groups:
        if len(row) != 4:
            continue
        key = kh, g
        if not damaged:
            clean.add(key)
        if all(v is not None and v > 0 for v in values):
            positive.add(key)
            a, b, c, d = values
            if c > a > d > b:
                ranked.add(key)
        colours = decode(row, operators)
        if not colours:
            continue
        readable.add(key)
        if any(rules(colours)):
            mixed = tuple(i for i, x in enumerate(colours, 1) if len(x) > 1)
            if len(mixed) == 2:
                arrangements[mixed] += 1
                if mixed == (1, 2):
                    marked[key] = values
    selected = set(marked) & positive
    other = (positive & readable) - selected
    print(label, "positions of mixtures", arrangements)
    print("By colour", Counter(kh for kh, g in marked), "all positive", len(positive),
          "rank matches", len(ranked), "both", len(selected & ranked), "of", len(selected),
          "without B/C", len(selected & ranked & clean), "unique vectors", len({marked[k] for k in selected}))
    print("Among other colour-readable positive rows", len(other & ranked), "of", len(other))
    if label == "OKR":
        for (kh, g), v in marked.items():
            print(f"  {kh} G{g}", v)
        print("Rank only", sorted(ranked - selected))
        assert (len(readable), len(other), len(other & ranked)) == (526, 255, 2)
    assert Counter(kh for kh, g in marked) == {"KH0159": 3, "KH0165": 12, "KH0196": 1}
    assert len(selected) == 14 and selected <= ranked


def search(label, groups, operators=":", exact=True, width=4):
    # A pattern specifies the extra position in the long row, the mixture
    # in the short row, and an unordered pair of its other three positions.
    rows = defaultdict(lambda: {width: defaultdict(list), width+1: defaultdict(list)})
    counts = Counter()
    for kh, g, row, _, _ in groups:
        if len(row) not in (width, width+1):
            continue
        colours = decode(row, operators)
        if not colours:
            continue
        rows[kh][len(row)][colours].append(g)
        counts[len(row)] += 1

    hits = defaultdict(set)
    unordered = set()
    eligible = matched = 0
    for kh, widths in rows.items():
        short, long = widths[width], widths[width+1]
        if not short or not long:
            continue
        eligible += 1
        short_rules = {rule for r in short for rule in rules(r)}
        bags = {tuple(sorted(r)) for r in short if any(rules(r))}
        matched_here = False
        for r in long:
            for gap in range(width+1):
                reduced = r[:gap] + r[gap+1:]
                if tuple(sorted(reduced)) in bags:
                    unordered.add(kh)
                if reduced in short:
                    matched_here = True
                if exact and reduced not in short:
                    continue
                for rule in rules(reduced):
                    if rule in short_rules:
                        hits[gap+1, *rule].add(kh)
                        if label == "OKR":
                            print(kh, "5-cord groups", long[r], "4-cord groups", short[reduced],
                                  "extra", gap+1, "mixture and components", rule)
        matched += matched_here
    shared = {key: sorted(ids) for key, ids in hits.items() if len(ids) > 1}
    print(label, "rows", counts[width], counts[width+1], "both widths", eligible,
          "any exact reduction", matched, "rules hit", len(hits), "shared", shared)
    if label == "OKR":
        print("Ignoring order", sorted(unordered))
    return shared


def audit(db):
    cords = defaultdict(dict)
    for kh, p, end, length, value, last in db.execute("""
        SELECT m.okr_num, c.cord_ordinal, c.termination, c.cord_length,
               sum(k.knot_value_type), max(t.start_pos)
        FROM cord c JOIN khipu_main m USING(khipu_id)
        LEFT JOIN knot k ON k.cord_id=c.cord_id
        LEFT JOIN knot_cluster t ON t.cluster_id=k.cluster_id AND t.cord_id=c.cord_id
        WHERE c.cord_level=1 AND m.okr_num IN ('KH0159','KH0165')
        GROUP BY c.cord_id ORDER BY c.cord_ordinal
    """):
        cords[kh][p] = value
        if end == "B":
            print(kh, "broken", p, "surviving", value, "last cluster / length", last, length)
    a, b = cords["KH0159"], cords["KH0165"]
    assert [b[i]+b[i+5] for i in range(1, 6)] == [a[i] for i in range(14, 19)]
    for obj, p in [(b, 1), (b, 6), (a, 14)]:
        assert obj[p+2] > obj[p] > obj[p+4] > obj[p+1] > obj[p+3]
    for header, first in [(4, 16), (9, 45)]:
        third = [b[p+2] for p in range(first, first+24, 4)]
        print("Short third cords", third, "vs fourth total", b[header])
        assert min(third) > b[header]

    # G21 omits the fourth field. Only intact unknotted cords count as blanks here.
    starts = [69, 74, 79, 84, 89, 93, 98, 103, 108]
    second = [b[p+1] for p in starts]
    assert [p for p, v in b.items() if v is None] == [14, 39, 65, 66, 106, 111]
    detail = sum(b[p+3] or 0 for p in starts if p != 89)
    print("p14 from detail, header, cross-object difference", detail, b[4], a[17]-b[9])
    assert detail == b[4] == a[17]-b[9] == 660
    broken = [70, 75, 104]
    known = sum(second) - sum(b[p] for p in broken)
    target = b[12] - known
    assert b[12] == b[2] - sum(b[p] for p in range(17, 39, 4)) == 720
    assert target == 270 and all(v % 10 == 0 and v < 100 for v in second)
    assert [b[p] for p in (74, 76, 77, 78)] == [b[p] for p in (79, 81, 82, 83)]
    print("Second field", second, "intact", known, "required", target)
    for step in [10, 1]:
        candidates = product(*(range(b[p], 100, step) for p in broken))
        totals = Counter(sum(x) for x in candidates)
        assert totals[target] == (1 if step == 10 else 406)
        print("Step", step, "solutions at target -10, exact, +10",
              [totals[target+d] for d in (-10, 0, 10)])
    print("Third field detail vs p13", sum(b[p+2] for p in starts), b[13])
    print("G10-16 minus G2 in fields 1 and 3",
          [sum(b[p+i] or 0 for p in [40, 45, 49, 53, 57, 61, 65])-b[6+i] for i in (0, 2)])


if __name__ == "__main__":
    if not DB.is_file() or not MASTER.is_file():
        raise SystemExit("Place khipu.db and maestro_cuerdas.csv in data/ as described in data/README.md.")
    with sqlite3.connect(DB.as_uri()+"?mode=ro", uri=True) as db:
        groups = list(okr_groups(db))
        master = list(master_groups())
        four_cords("OKR", groups)
        four_cords("Broader", groups, ":%-")
        four_cords("Master", master)
        result = search("OKR", groups)
        assert result == {(4, 1, 3, 4): ["KH0159", "KH0165"]}
        clean = [r for r in groups if r[:2] not in ANCHORS and not r[3]]
        checks = [search("No anchors or broken/cut rows", clean),
                  search("Broader colour operators", groups, ":%-"),
                  search("Master", master)]
        assert all(check == result for check in checks)
        search("Different palettes allowed", groups, ":%-", exact=False)
        for n in (3, 5, 6):
            search(f"Width {n} to {n+1}", groups, width=n)
        audit(db)
