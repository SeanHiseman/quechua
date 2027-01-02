"""Are the knotless coloured groups on UR231 free text or fixed slots? Run: python studies/colour-neighbours/ur231.py"""
import random
import sqlite3
from collections import Counter, defaultdict
from pathlib import Path

db = sqlite3.connect((Path(__file__).resolve().parents[2] / "data/khipu.db").as_uri() + "?mode=ro", uri=True)
total = Counter()
for cord, v in db.execute("select k.CORD_ID, k.KNOT_VALUE_TYPE from knot k join cord c using(CORD_ID) join khipu_main m on m.KHIPU_ID = c.KHIPU_ID where OKR_NUM = 'KH0468'"):
    total[cord] += float(v or 0)
colours = defaultdict(list)
for cord, c in db.execute("select a.CORD_ID, a.FULL_COLOR from ascher_cord_color a join cord c using(CORD_ID) join khipu_main m on m.KHIPU_ID = c.KHIPU_ID where OKR_NUM = 'KH0468' order by 1, RANGE_BEG"):
    colours[cord].append(c or "?")
cords, side = defaultdict(list), Counter()
for g, cord in db.execute("select cc.ORDINAL, c.CORD_ID from cord c join cord_cluster cc using(CLUSTER_ID) join khipu_main m on m.KHIPU_ID = c.KHIPU_ID where OKR_NUM = 'KH0468' and CORD_LEVEL = 1 order by 1, CORD_ORDINAL"):
    cords[g].append(cord)
where = {cord: g for g, cs in cords.items() for cord in cs}
for cord, parent in db.execute("select c.CORD_ID, c.PENDANT_FROM from cord c join khipu_main m using(KHIPU_ID) where OKR_NUM = 'KH0468' and CORD_LEVEL = 2"):
    if parent in where:
        side[where[parent]] += total[cord] > 0
groups = [(Counter("/".join(colours[c]) for c in cords[g]).most_common(1)[0][0], int(sum(total[c] for c in cords[g]))) for g in sorted(cords)]
blank = [v == 0 for _, v in groups]
print("groups", len(groups), "without a knot value", sum(blank), "| of those, with a knotted side cord:", sum(blank[g - 1] and side[g] > 0 for g in cords))

rng = random.Random(1)
def lag_score(seq, lag):
    return sum(a == b for a, b in zip(seq, seq[lag:])) / (len(seq) - lag)
for label, seq in (("colour", [c for c, _ in groups]), ("blank or not", blank)):
    scores = {lag: lag_score(seq, lag) for lag in range(2, 31)}
    best = max(scores, key=scores.get)
    null = [max(lag_score(s, lag) for lag in scores) for s in (rng.sample(seq, len(seq)) for _ in range(2000))]
    print(f"{label}: best repeat distance {best}, agreement {scores[best]:.0%}, shuffled best {sum(null) / 2000:.0%}, p = {(1 + sum(x >= scores[best] for x in null)) / 2001:.4f}")

anchors = [i for i, (c, v) in enumerate(groups) if c == "0D" and v]
print("sections start at groups", [i + 1 for i in anchors])
for slot in range(-3, 11):
    row = [groups[a + slot] if 0 <= a + slot < len(groups) else None for a in anchors]
    print("%3d " % slot + " | ".join("%-12s" % (f"{x[0]} {x[1] or '-'}" if x else "") for x in row))
