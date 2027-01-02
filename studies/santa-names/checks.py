"""Follow-up checks made after the names were read. Run: python studies/santa-names/checks.py data/santa_names.csv"""
import csv, random, sys
from collections import Counter, defaultdict
from itertools import combinations
from names import SIZES, first_cords, load, plain


def repeats(runs):
    return sum(a == b for run in runs for a, b in zip(run, run[1:]))


first = first_cords(load())
rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")))
colours, names = defaultdict(list), defaultdict(list)
for khipu, colour, _ in first:
    colours[khipu].append(colour)
for r in rows:
    names[r["lineage"]].append(plain(r["name"]))
rng = random.Random(1)
for label, groups in (("colours", colours), ("names", names)):
    runs = list(groups.values())
    print(label, Counter(x for run in runs for x in run).most_common(6))
    null = [repeats([rng.sample(run, len(run)) for run in runs]) for _ in range(20000)]
    seen = repeats(runs)
    print("  neighbours alike: %d of %d, shuffled mean %.1f, share of shuffles as low %.5f" % (
        seen, sum(len(run) - 1 for run in runs), sum(null) / len(null), sum(x <= seen for x in null) / len(null)))

halves = [sum(SIZES[x] for x in half) for half in combinations(SIZES, 3)]
fits = lambda recto: any(abs(recto - h) <= 5 and abs(133 - recto - (130 - h)) <= 5 for h in halves)
print("recto counts from 0 to 133 that some 3+3 split matches within 5: %d of 134" % sum(map(fits, range(134))))
