"""How many people could one consistent first-name/colour key accommodate?"""
import csv
import re
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path

from readings import groups


def best(names, colours):
    # Edge weights count usable places on each side. Auction with integral
    # scaling. At termination, verify optimality against the price upper bound.
    scale = len(names) + 1
    weights = [[scale * (min(r, x) + min(v, y)) for x, y in colours] for r, v in names]
    free = list(range(len(names)))
    price = [0] * len(colours)
    owner = {}
    while free:
        i = free.pop()
        bids = [w-p for w, p in zip(weights[i], price)]
        second, high = sorted(bids)[-2:]
        j = bids.index(high)
        price[j] += high - second + 1
        if j in owner:
            free.append(owner[j])
        owner[j] = i
    matched = sum(weights[i][j] for j, i in owner.items())
    bound = sum(price) + sum(max(w-p for w, p in zip(row, price)) for row in weights)
    assert matched // scale == bound // scale and len(owner) == len(names)
    return matched // scale


def split(table, recto):
    return [(sum(row[i] for i in recto), sum(row[i] for i in range(6) if i not in recto))
            for row in table.values()]


def frequencies(rows, paper=True):
    counts = defaultdict(Counter)
    for k, block in rows.items():
        for j, row in enumerate(block):
            code = re.sub(r"\([^)]*\)", "", row[0]["color"])
            side = row[0]["union"]
            if k == "UR090" and paper:
                side = ("V"*10 + "RRRVVRR")[j]  # Note 21
            if k == "UR092" and side == "U":
                side = "R"  # The loose p7 gives way to p8, same colour.
            assert side in ("R", "V")
            counts[code][side] += 1
    return [(v["R"], v["V"]) for v in counts.values()]


def pooled(pairs):
    return [(r+v, 0) for r, v in pairs]


def one_merge(names, colours):
    # Give the proposed key its most favourable merger from 33 codes to 32.
    def merged(i, j):
        a, b = colours[i]
        x, y = colours[j]
        return [(a+x, b+y)] + [v for k, v in enumerate(colours) if k not in (i, j)]
    return max(best(names, merged(i, j)) for i, j in combinations(range(len(colours)), 2))


if __name__ == "__main__":
    with Path(__file__).with_name("names.csv").open(encoding="utf-8") as f:
        reader = csv.reader(f)
        places = next(reader)[1:]
        table = {name: list(map(int, row)) for name, *row in reader}
    assert list(map(sum, zip(*table.values()))) == [18, 9, 32, 23, 7, 41]
    rows = groups()
    colours = frequencies(rows)
    assert len(colours) == 33 and list(map(sum, zip(*colours))) == [63, 70]
    print("Colour counts", len(colours), Counter(map(sum, colours)), list(map(sum, zip(*colours))))
    for paper in (True, False):
        codes = frequencies(rows, paper)
        scores = [(best(split(table, g), codes), [places[i] for i in g])
                  for g in combinations(range(6), 3)]
        print("Note 21" if paper else "Catalogue with p8", sorted(scores, reverse=True)[:3])

    for spelling, expected in (("Juco as Juan", (105, 102, 110)),
                               ("Juco separate", (106, 102, 109)),
                               ("More spellings", (107, 102, 110))):
        variant = table.copy()
        if spelling == "Juco as Juan":
            variant["Juo"] = [a+b for a, b in zip(table["Juo"], variant.pop("Juco"))]
        if spelling == "More spellings":
            variant["Donmingo"] = [0, 0, 0, 1, 0, 0]
            variant["Domingo"] = [0, 0, 4, 0, 1, 3]
            variant["Xpual"] = [0, 0, 1, 0, 0, 0]
            variant["Xpoval"] = [0, 0, 0, 0, 0, 1]
        names = split(variant, (0, 1, 2))
        print(spelling, len(names), "singletons", sum(sum(x) == 1 for x in names))
        scores = best(pooled(names), pooled(colours)), best(names, colours), one_merge(names, colours)
        print("Pooled, by side, by side with one merger", scores)
        assert scores == expected
