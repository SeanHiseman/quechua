"""UR113. Use the catalogue values for the colour test throughout."""
import sqlite3
from collections import Counter, defaultdict
from fractions import Fraction
from math import comb
from pathlib import Path
from statistics import median

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
if not db.exists():
    db = next((here.parents[2] / "datasets/open-khipu-repository-2.1.0").rglob(db.name))
con = sqlite3.connect(db.resolve().as_uri() + "?mode=ro", uri=True)

roots, number, group, broken = {}, {}, {}, set()
children = defaultdict(list)
for k, i, level, parent, n, g, end in con.execute("""
        SELECT investigator_num, cord_id, cord_level, pendant_from, cord_ordinal,
               cluster_id, termination FROM cord JOIN khipu_main USING(khipu_id)
        ORDER BY cord_ordinal, cord_id"""):
    if level == 1:
        roots[i], number[i], group[i] = k, n, g
    elif level > 1:
        children[parent].append(i)
    if end == "B":
        broken.add(i)

colour = dict(con.execute("""SELECT cord_id, full_color FROM ascher_cord_color
    WHERE pcord_flag=0 GROUP BY cord_id HAVING count(*)=1"""))
knots, value = defaultdict(list), Counter()
for i, typ, count, amount, pos in con.execute("""
        SELECT k.cord_id, group_concat(DISTINCT k.type_code), count(*),
               sum(k.knot_value_type), z.start_pos FROM knot k
        JOIN knot_cluster z ON k.cluster_id=z.cluster_id AND k.cord_id=z.cord_id
        GROUP BY k.cord_id, k.cluster_id ORDER BY z.start_pos, k.cluster_id"""):
    knots[i].append((typ, count, amount, pos))
    value[i] += amount

ur = {number[i]: i for i in roots if roots[i] == "UR113"}
subtotal = {i: sum(value[j] for j in children[i]) for i in roots}
rows = [i for i in roots if value[i] > 0 and len(children[i]) >= 2]


def dark(i):
    return colour.get(children[i][-1]) in {"KB", "KB-W", "W-KB", "W:KB", "KB:W"}


def matches(i):
    return value[i] == subtotal[i]


def prefix(i):
    return sum(value[j] for j in children[i][:-1])


def eligible(i):
    return (i not in broken and broken.isdisjoint(children[i])
            and 0 < prefix(i) < value[i])


def flat(i):
    return not any(children[j] for j in children[i])


def table(label, items):
    counts = Counter((dark(i), matches(i)) for i in items)
    print(label, "dark/other (exact, total)", [
        (counts[d, True], counts[d, True]+counts[d, False]) for d in (True, False)])


local = [i for i in rows if roots[i] == "UR113"]
print("Original balances", sum(map(matches, local)), len(local))
test = [i for i in rows if eligible(i) and flat(i)]
sample = [i for i in test if roots[i] == "UR113"]
table("UR113", sample)
table("UR113 before screening", local)
table("UR113 deeper", [i for i in local if eligible(i) and not flat(i)])
table("UR169", [i for i in test if roots[i] == "UR169"])
table("Others", [i for i in test if roots[i] not in {"UR113", "UR169"}])
print("Dark endings by object", Counter(roots[i] for i in test if dark(i)))
assert len(sample) == 41 and sum(map(dark, sample)) == 17
assert sum(map(matches, sample)) == 12 and all(dark(i) for i in sample if matches(i))
for i in sample:
    last = children[i][-1]
    print(number[i], colour.get(last), "predicted, actual", value[i]-prefix(i), value[last])

# Shuffle the dark label among last cords inside each stratum. Since every
# success is dark, the maximum possible overlap has a closed-form probability.
for name, key in [
    ("group", lambda i: group[i]),
    ("group and number of children", lambda i: (group[i], len(children[i]))),
    ("prefix and number of children", lambda i: (prefix(i), len(children[i]))),
    ("parent, prefix and count", lambda i: (value[i], prefix(i), len(children[i]))),
]:
    strata = defaultdict(list)
    for i in sample:
        strata[key(i)].append(i)
    chance, informative = Fraction(1), 0
    for bucket in strata.values():
        n, d, h = len(bucket), sum(map(dark, bucket)), sum(map(matches, bucket))
        if 0 < d < n and h:
            chance *= Fraction(comb(d, h), comb(n, h))
            informative += h
    print(name, "informative hits, conditional fraction", informative, chance)

# For each test group, compare majority predictions learned on the other groups.
def large(i):
    return value[i]-prefix(i) >= max(value[j] for j in children[i][:-1])


for name, key in [("constant", lambda i: 0), ("count", lambda i: len(children[i])),
                  ("largest", large), ("dark ending", dark)]:
    score = Counter()
    for i in sample:
        peers = [j for j in sample if group[j] != group[i] and key(j) == key(i)]
        guess = sum(map(matches, peers)) > len(peers)/2
        score[guess, matches(i)] += 1
    print(name, "(predicted, actual)", score)

# Compare rows by the ranks of the three visible quantities. Ties get one vote each.
features = {i: (value[i], prefix(i), len(children[i])) for i in sample}
ranks = {i: tuple(sum(v[h] < x for v in features.values()) for h, x in enumerate(xs))
         for i, xs in features.items()}
score = Counter()
for i in sample:
    distances = {j: sum(abs(a-b) for a, b in zip(ranks[i], ranks[j]))
                 for j in sample if group[j] != group[i]}
    closest = min(distances.values())
    peers = [j for j in distances if distances[j] == closest]
    score[sum(map(matches, peers)) > len(peers)/2, matches(i)] += 1
print("Closest by quantities and count", score)

# Independent place-value check. Never replace a recorded number.
def higher(i):
    if len(knots[i]) != 2:
        return None
    (a, n, v, _), (b, m, w, _) = knots[i]
    if a == "S" and v == n*10 and b in ("L", "E") and m == 1 and 1 <= w <= 9:
        return 100*n + w


reference = []
for i in ur.values():
    if group[i] == group[ur[150]] or len(knots[i]) != 3:
        continue
    a, b, c = [r[2] for r in knots[i]]
    if 100 <= a <= 900 and a%100 == 0 and 10 <= b <= 90 and b%10 == 0 and 1 <= c <= 9:
        reference.append([r[3] for r in knots[i]])
print("Reference rows", len(reference))
for band in zip(*reference):
    print("min, median, max", min(band), median(band), max(band))
two = [i for i in ur.values() if higher(i) is not None]
print("UR113 two clusters", len(two), Counter(knots[i][0][3] for i in two))
for i in two:
    if knots[i][0][3] <= max(r[0] for r in reference):
        print("In hundreds range", number[i], value[i], higher(i), subtotal[i])
screen = [i for i in rows if higher(i) is not None and sum(value[j]>0 for j in children[i]) >= 2]
hits = [i for i in screen if higher(i) == subtotal[i]]
print("Screen, original hits, higher hits", len(screen), sum(map(matches, screen)), len(hits))
for i in hits:
    print(roots[i], number[i], i, knots[i], [value[j] for j in children[i]])
    if roots[i] != "UR113":
        print("Comparators", [(number[j], knots[j]) for j in roots if roots[j] == roots[i]
              and len(knots[j]) == 2 and abs(number[i] - number[j]) <= 5])
assert len(hits) == 4 and len(screen) == 415
for n in range(150, 157):
    i = ur[n]
    print(n, knots[i], [(colour.get(j), value[j]) for j in children[i]])
assert {number[i] for i in hits if roots[i] == "UR113"} == {150, 151}
for n in (150, 151):
    i = ur[n]
    assert {i, *children[i]}.isdisjoint(broken)
    print("Candidate", n, "last amount predicted from position and prefix", higher(i)-prefix(i))
