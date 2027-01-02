# Rules: which features of a cord go with its amount when the amount is knotted again?

Written 2 January 2027 by Claude Code, before any cord feature was compared across a repeat found by this study.

## What I had already seen

- The repeated runs themselves, found from amounts only (`pairs.py`): 38 runs with a score of at least 30, where shuffled khipus give 0.1. Which khipus they join, their lengths, directions and museum numbers, and differences of cord length.
- Coverage on some khipus of ply, attachment, knot direction and side cords, and their number of colours. No comparison between two sides.
- Earlier studies compared colours or side cords on UR064/UR068, UR009/UR021, KH0049/UR122, UR1175/UR233 and the MM/UR212 family. These are marked "compared before". Published work reports that copies at Puruchuco and elsewhere correspond, and that UR066 and UR067 differ in knot direction. Urton 2005 on duplicate khipus could not be fetched and has not been read. Farfán and Koile (2026) give colour codes for six pairs; I have not read their table.

## Data

- Runs: `pairs.py` as it stands (at least 5 equal amounts, 4 different, score 30). A pair of khipus is one object recorded twice, and left out, if 80% of matched cords agree in length within 1 cm.
- Khipus joined by a run form one family. Each family weighs the same.
- Features: colour (as written, without positions), ply, attachment (recto or verso), main knot direction, having side cords. Unknown values are skipped.

## Controls

1. **Shift:** the second side of each run is rotated. This keeps its blocks of one colour or one direction, its recorder and its mix of values.
2. **Place:** the match is compared with cords of the second khipu at the same place in their group, outside the run. This guards against a colour that belongs to the place and not to the entry.

## Pass

A feature goes with the entry if, for **both** controls: p <= 0.01 (five features), p <= 0.05 after leaving out any one family, and p <= 0.05 on the families not compared before. Anything else is "not shown". A feature is not reported to change between copies merely because it did not pass.

## Limits known in advance

- A feature that depends on the size of the number would also pass the shift control.
- A pass says the feature follows the repeated entry. It does not say what it means.
- One person may have made both sides. The shift control allows for their general habits, not for a habit tied to particular amounts.

## Power

`python travel.py power` plants agreement on made-up second sides (the real side rotated, then cords copied with chance q). If the chance of passing at q = 0.5 is under 50% for a feature, a failure of that feature is reported as "cannot tell". If it is under 50% for all five, the test is not run.

## Changed after the first power run, before the real comparison

The first version of the place control left the matched cord out of its own pool. Under no effect that overstates a match, and it also threw away matches found nowhere else in the pool. The matched cord is now one of the candidates. The first run's chances of passing at q = 0.5 were: colour 12%, ply 0%, attachment 0%, knot direction 0%, side cords 44%; by the rule above the test would not have been run. No real comparison had been made.
