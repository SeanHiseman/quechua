"""Do neighbouring single-colour groups avoid sharing a colour? Run: python studies/colour-neighbours/neighbours.py"""
import csv
import random
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
db = sqlite3.connect((here.parents[1] / "data/khipu.db").as_uri() + "?mode=ro", uri=True)
SANTA = {"UR087", "UR088", "UR089", "UR090", "UR091", "UR092"}


def colour(text):
    parts = []
    for part in text.split("/"):
        for op in ":-":
            if op in part:
                part = op.join(sorted(part.split(op)))
        parts.append(part)
    return "/".join(parts)


colours = defaultdict(list)
for cord, full in db.execute("select CORD_ID, FULL_COLOR from ascher_cord_color where PCORD_FLAG = 0 order by CORD_ID, RANGE_BEG"):
    colours[cord].append(full or "?")
khipus = defaultdict(list)
for okr, ur, place, cord, cluster, start, end in db.execute(
        "select k.OKR_NUM, k.INVESTIGATOR_NUM, k.PROVENANCE, c.CORD_ID, cc.ORDINAL, cc.START_POSITION, cc.END_POSITION"
        " from cord c join khipu_main k on k.KHIPU_ID = c.KHIPU_ID join cord_cluster cc on cc.CLUSTER_ID = c.CLUSTER_ID"
        " where c.CORD_LEVEL = 1 and coalesce(cc.GROUPING_CLASS, '') = '' order by k.KHIPU_ID, cc.ORDINAL, c.CORD_ORDINAL"):
    if ur not in SANTA:
        name = colour("/".join(colours[cord])) if colours[cord] else "?"
        khipus[okr, ur, place or ""].append((None if "?" in name else name, cluster, start, end))


def by_gap(rows):
    """Chains of single-colour groups, each separated from the next by a real gap."""
    groups = defaultdict(list)
    for r in rows:
        groups[r[1]].append(r)
    groups = [groups[k] for k in sorted(groups)]
    pitch = [(g[0][3] - g[0][2]) / (len(g) - 1) for g in groups if len(g) > 1 and g[0][3] > g[0][2]]
    if not pitch:
        return []
    need = max(1, 2 * median(pitch))
    chains, last = [[]], None
    for g in groups:
        single = len(g) > 1 and None not in {r[0] for r in g} and len({r[0] for r in g}) == 1
        if last is None or g[0][2] - last < need or not single:
            chains.append([])
        if single:
            chains[-1].append(g[0][0])
        last = g[0][3]
    return [c for c in chains if len(c) > 1]


def by_width(rows):
    """Bands of a constant width, read from colour alone."""
    runs = []
    for r in rows:
        if runs and runs[-1][0] == r[0]:
            runs[-1][1] += 1
        else:
            runs.append([r[0], 1])
    widths = Counter(n for c, n in runs if n >= 3 and c)
    if not widths:
        return []
    width = widths.most_common(1)[0][0]
    if sum(n for c, n in runs if c and n % width == 0) < 0.7 * len(rows):
        return []
    chains = [[]]
    for c, n in runs:
        if c and n % width == 0:
            chains[-1] += [c] * (n // width)
        else:
            chains.append([])
    return [c for c in chains if len(c) > 1]


def matches(chains):
    return sum(a == b for c in chains for a, b in zip(c, c[1:]))


out = []
for method, chain in (("gaps", by_gap), ("width", by_width)):
    rng, counted = random.Random(2026), []
    for (okr, ur, place), rows in khipus.items():
        chains = chain(rows)
        pool = [x for c in chains for x in c]
        if len(pool) < 5 or len(set(pool)) < 2:
            continue
        seen, null = matches(chains), []
        for _ in range(2000):
            rng.shuffle(pool)
            it = iter(pool)
            null.append(matches([[next(it) for _ in c] for c in chains]))
        mean = sum(null) / 2000
        if mean >= 2:
            counted.append([method, okr, ur, place, len(pool), len(set(pool)), sum(len(c) - 1 for c in chains), seen, round(mean, 1),
                            (1 + sum(x <= seen for x in null)) / 2001, (1 + sum(x >= seen for x in null)) / 2001])
    seen, mean = sum(r[7] for r in counted), sum(r[8] for r in counted)
    print(f"\n{method}: {len(counted)} khipus, {sum(r[4] for r in counted)} groups. matches {seen}, expected {mean:.0f}")
    print("  at or below half of expected:", sum(r[7] <= r[8] / 2 for r in counted), "| avoid p<.01:", sum(r[9] < .01 for r in counted),
          "| cluster p<.01:", sum(r[10] < .01 for r in counted), "| breakers:", sum(r[4] >= 10 and r[7] >= r[8] for r in counted))
    for r in sorted(counted, key=lambda r: r[7] / r[8]):
        print("  %-7s %-10s %-24.24s groups %3d colours %2d pairs %3d matches %3d expected %5.1f  p_low %.4f p_high %.4f" % tuple(r[1:]))
    out += counted
with open(here / "khipus.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow("method okr investigator place groups colours pairs matches expected p_low p_high".split())
    w.writerows(out)
