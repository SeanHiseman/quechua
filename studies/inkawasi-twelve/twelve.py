"""Compare ordered entries on UR258 and UR277 against the full OKR catalogue."""
import sqlite3
from collections import Counter, defaultdict
from functools import cache
from math import factorial
from pathlib import Path

db = Path(__file__).resolve().parents[2] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
raw = Counter(dict(con.execute("""
    SELECT cord_id, sum(knot_value_type) FROM knot GROUP BY cord_id""")))
pendants, children = defaultdict(list), defaultdict(list)
num, group, end = {}, {}, {}
for k, i, n, level, parent, g, term in con.execute("""
    SELECT investigator_num, cord_id, cord_ordinal, cord_level, pendant_from,
           cluster_id, termination FROM cord JOIN khipu_main USING(khipu_id)
    WHERE cord_level > 0 ORDER BY cord_ordinal, cord_id"""):
    num[i], group[i], end[i] = n, g, term
    if level == 1:
        pendants[k].append(i)
    else:
        children[parent].append(i)


@cache
def entry(i):
    return raw[i] + sum(map(entry, children[i]))


def runs(width):
    for name, cords in pendants.items():
        for start in range(len(cords) - width + 1):
            row = cords[start:start+width]
            if all(num[i] == num[row[0]] + j for j, i in enumerate(row)):
                yield name, num[row[0]], row


def distance(left, right):
    return sum(abs(a-b) for a, b in zip(left, right, strict=True))


def rank(target, slots, candidates, read):
    scores = sorted((distance(target, [read(row[j]) for j in slots]), k, n)
                    for k, n, row in candidates)
    print(len(scores), "comparisons, closest (difference, record, start)", scores[:3])
    return scores


def placements(left, right):
    """Count labelled assignments with at most the observed absolute difference."""
    @cache
    def count(mask, budget):
        if budget < 0:
            return 0
        if not mask:
            return 1
        i = len(left) - mask.bit_count()
        return sum(count(mask ^ (1 << j), budget - abs(left[i]-v))
                   for j, v in enumerate(right) if mask & (1 << j))

    return count((1 << len(right))-1, distance(left, right)), factorial(len(right))


u, v = pendants["UR258"], pendants["UR277"]
assert [num[i] for i in u] == list(range(1, 42))
assert [num[i] for i in v] == list(range(1, 151))
for cords in (u, v):
    print("Group sizes", list(Counter(group[i] for i in cords).values()))
windows = list(runs(12))
print(len(windows), "runs on", len({k for k, _, _ in windows}), "records")
other = [r for r in windows if r[0] != "UR258"]
print("Main 11 with entry 28", [(k, num[i]) for k, row in pendants.items()
                                for i in row if raw[i] == 11 and entry(i) == 28])

source = u[28:40]
target = list(map(entry, source))
print("UR258 p29", target, sum(target))
assert sum(target) == 258 and raw[u[40]] == 250 and end[u[40]] == "B"
for slots in (range(12), [j for j in range(12) if j != 3]):
    scores = rank([target[j] for j in slots], slots, other, entry)
    assert [(k, n) for _, k, n in scores[:2]] == [("UR277", 4), ("UR277", 103)]

for row in (v[3:15], v[102:114]):
    values = list(map(entry, row))
    print("UR277", num[row[0]], values, sum(values))
    for read in (raw.__getitem__, lambda i: raw[i]+sum(raw[j] for j in children[i]), entry):
        print("Difference", distance(map(read, source), map(read, row)))
    needed = [a-raw[i] for a, i in zip(target, row)]
    attached = [entry(i)-raw[i] for i in row]
    print("Reassigning branches", placements(needed, attached))

# UR258 p1 checks the main-only reading of its first twelve. On UR277 the
# first four precede the cord that breaks just after its tens at p60.
early = [raw[i] for i in u[2:14]]
middle = v[55:67]
assert sum(early) == raw[u[0]] == 347
scores = rank(early[:4], range(4), other, entry)
assert scores[0] == (1, "UR277", 56)
gaps = [a-entry(i) for a, i in zip(early, middle)]
print("UR258 p3", early, sum(early))
print("UR277 p56", list(map(entry, middle)), "differences", gaps)
print("Upper bound assigning gaps to every broken main",
      sum(raw[i] + (g if end[i] == "B" else 0) for i, g in zip(middle, gaps)))
print("Next eight differences", [raw[i]-entry(j) for i, j in zip(u[14:22], v[67:75])])

first, last = v[15:23], v[115:123]
print("UR277 second rows", [raw[i] for i in first], [raw[i] for i in last])
known = [j for j, i in enumerate(last) if end[i] != "B"]
scores = rank([raw[last[j]] for j in known], known,
              (r for r in runs(8) if r[2] != last), raw.__getitem__)
assert scores[0] == (2, "UR277", 16)
for i, j in zip(first, last):
    if raw[j] == 0 and end[j] == "B":
        print("Missing", num[j], "main or combined analogue", raw[i], entry(i))

# Check the last five against p55. The three lower figure eights all follow
# another units knot. The ordinary units figure eight on p101 stays at one.
for i in [v[54], *v[96:101]]:
    knots = con.execute("""
        SELECT start_pos, type_code, sum(knot_value_type)
        FROM knot JOIN knot_cluster USING(cluster_id) WHERE knot.cord_id = ?
        GROUP BY cluster_id ORDER BY start_pos""", (i,))
    print(num[i], end[i], list(knots))
gap = raw[v[54]] - sum(raw[i] for i in v[96:101])
print("p99 residual at full and half weight", gap, gap - 0.5 + 2*0.5)
