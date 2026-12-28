"""Recover row positions from AS175 summaries and UR232 detail, then check the cords."""
import csv
import sqlite3
from collections import Counter, defaultdict
from itertools import combinations, product
from pathlib import Path

here = Path(__file__).resolve().parent
db = here.parents[1] / "data/khipu.db"
con = sqlite3.connect(db.as_uri() + "?mode=ro", uri=True)
groups = defaultdict(lambda: defaultdict(list))
number, end, length, last, value, singles, turns = {}, {}, {}, {}, {}, {}, {}
for k, g, i, n, e, size, pos, v, s, t in con.execute("""
    SELECT okr_num, c.cluster_id, c.cord_id, cord_ordinal, termination, cord_length,
           max(z.start_pos), sum(knot_value_type), sum(type_code='S'), sum(num_turns)
    FROM cord c JOIN khipu_main USING(khipu_id)
    LEFT JOIN knot k ON c.cord_id=k.cord_id
    LEFT JOIN knot_cluster z ON k.cluster_id=z.cluster_id
    WHERE cord_level=1 AND okr_num IN ('KH0192','KH0469','KH0470')
    GROUP BY c.cord_id ORDER BY cord_ordinal"""):
    groups[k][g].append(i)
    number[i], end[i], length[i], last[i] = n, e, size, pos
    value[i], singles[i], turns[i] = v or 0, s or 0, t or 0

as175 = list(groups["KH0192"].values())
assert list(map(len, as175)) == [4] + [5]*44
as175[0].insert(0, None)
target = [[value[i] for i in r] for r in as175[21:24]]
u = list(groups["KH0469"].values())
assert list(map(len, u)) == [6]*18 + [5, 6, 6]
p = [i for g in groups["KH0470"].values() for i in g]
assert [number[i] for i in p] == list(range(1, 127))
assert all(last[r[3]] is None for r in u) and all(last[i] is None for i in p[2::6])
u232 = [r[:3]+r[4:] for r in u]
u232[18].append(None)
u233 = [p[j:j+2]+p[j+3:j+6] for j in range(0, 126, 6)]


def intact(i):
    return i is not None and end[i] != "B"


def triples(xs):
    return zip(xs[::3], xs[1::3], xs[2::3], strict=True)


def gap(i):
    return length[i] - last[i]


# Check every complete field, both directions and all three row positions.
for name, rows in [("UR233", u233), ("UR232", u232),
                   ("AS175 opening", as175[:21]), ("AS175 final", as175[24:])]:
    for field, ids in enumerate(zip(*rows), 1):
        if not all(map(intact, ids)):
            continue
        for label, measure in [("length", length.get), ("gap", gap)]:
            if label == "gap" and any(last[i] is None for i in ids):
                continue
            for op in (min, max):
                counts = Counter()
                for trio in triples(ids):
                    nums = list(map(measure, trio))
                    if nums.count(op(nums)) == 1:
                        counts[nums.index(op(nums))+1] += 1
                print(name, field, label, op.__name__, [counts[j] for j in (1, 2, 3)])

a = [r[2] for r in u232]
b = [r[2] for r in u233]
assert all(end[i] == "K" for i in a+b)
short = tuple(min(range(3), key=lambda j: gap(t[j])) for t in triples(a))
for ids, f in [(a, lambda i: -gap(i)), (b, length.get), (b, value.get)]:
    print("Middle margins", [f(y)-max(f(x), f(z)) for x, y, z in triples(ids)])
print("UR232 sets with units on all three", [j for j, t in enumerate(triples(a), 1)
                                             if all(value[i] % 10 for i in t)])
for c in (0, 0.5, 1, 1.5):
    for d in (0, 0.25, 0.5):
        adjusted = [length[i]+c*singles[i]+d*turns[i] for i in b]
        print("UR233 add-back", c, d, sum(y > max(x, z) for x, y, z in triples(adjusted)))

# Each sequence picks one row per set.
def select(seq):
    return [u232[3*j+h] for j, h in enumerate(seq)]


def residuals(role, seq):
    return [target[role][j]-sum(value[i] for i in col) if all(map(intact, col)) else None
            for j, col in enumerate(zip(*select(seq)))]


# Pool groups 22 and 23. For each possible last row per set, sum only intact
# pendants on the 14 rows left behind. Test each field's limit separately.
limit = [x+y for x, y in zip(*target[:2])]
bounds = {}
for seq in product(range(3), repeat=7):
    kept = [r for n, r in enumerate(u232) if n%3 != seq[n//3]]
    bounds[seq] = [sum(value[i] for i in col if intact(i)) for col in zip(*kept)]
for j, k in combinations(range(5), 2):
    valid = [s for s, v in bounds.items() if v[j] <= limit[j] and v[k] <= limit[k]]
    print("Fields", j+1, k+1, "possible last groups", len(valid))
    if (j, k) == (1, 4):
        final, = valid
for extra in (0, 1, 2):
    print("Extra units", extra, "choices", sum(v[1] <= limit[1]+extra and v[4] <= limit[4]+extra
                                              for v in bounds.values()))
print("Intact amounts on retained rows", bounds[final], "limits", limit)
for trio in triples(u232):
    print("Fields 2 and 5", [sum(value[r[j]] for j in (1, 4) if intact(r[j])) for r in trio])

# The shortest gap identifies a different row in each set.
assert all(x != y for x, y in zip(short, final))
first = tuple(3-x-y for x, y in zip(short, final))
recovered = first, short, final
print("First minus middle gaps", [gap(x[2])-gap(y[2]) for x, y in zip(select(first), select(short))])

# Separately, use only field 3. Two disjoint selections determine the remaining rows.
sums = {seq: sum(value[r[2]] for r in select(seq)) for seq in product(range(3), repeat=7)}
for tolerance in (0, 1):
    matches = [[s for s, total in sums.items() if abs(total-r[2]) <= tolerance] for r in target]
    print("Tolerance", tolerance, "selections", list(map(len, matches)))
    for j, k in combinations(range(3), 2):
        scores = Counter()
        for x, y in product(matches[j], matches[k]):
            if any(h == i for h, i in zip(x, y)):
                continue
            parts = [None]*3
            parts[j], parts[k] = x, y
            parts[3-j-k] = tuple(3-h-i for h, i in zip(x, y))
            physical = sum(h == i for h, i in zip(parts[1], short))
            other = sum(d == 0 for role, seq in enumerate(parts)
                        for n, d in enumerate(residuals(role, seq)) if n != 2)
            scores[physical, other] += 1
            if tolerance == 0 and (j, k) == (0, 2):
                assert recovered == tuple(parts)
        print("Summary groups", 22+j, 22+k, "ways", sum(scores.values()),
              "by (gap hits, other totals)", dict(scores))
        if tolerance == 0 and (j, k) == (0, 2):
            assert sum(scores.values()) == 1

assert recovered == tuple((j,)*7 for j in range(3))
for role, seq in enumerate(recovered):
    print("Group", role+22, "target minus detail, intact only", residuals(role, seq))
    for j, col in enumerate(zip(*select(seq))):
        missing = [i for i in col if not intact(i)]
        if len(missing) == 1:
            implied = target[role][j]-sum(value[i] for i in col if intact(i))
            print("Field", j+1, "pendant", number.get(missing[0]), "implied", implied)
for j in (0, 3, 4):
    print("Field", j+1, "UR232 minus AS175 detail",
          Counter(value[r[j]]-value[s[j]] for r, s in zip(u232, as175[24:])
                  if intact(r[j]) and intact(s[j])))

with (here / "readings.csv").open("w", newline="", encoding="utf-8") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow(["set", "row", "summary_group"] +
                 [f"UR232_f{j}_{label}" for j in range(1, 6) for label in ("p", "end", "value")] +
                 ["UR232_f3_cm", "last_start_cm", "gap_cm", "UR233_f3_p", "UR233_f3_cm",
                  "UR233_f3_value", "UR233_singles", "UR233_turns"])
    for n, (r, i, h) in enumerate(zip(u232, a, b, strict=True)):
        role = next(j for j, seq in enumerate(recovered) if seq[n//3] == n%3)
        out.writerow([1+n//3, n+1, role+22] +
                     [data.get(t) for t in r for data in (number, end, value)] +
                     [length[i], last[i], gap(i), number[h], length[h], value[h], singles[h], int(turns[h])])
