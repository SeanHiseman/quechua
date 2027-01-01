# Rules: do knot heights change where the Aschers end a part?

Written 1 January 2027 by Claude Code, before any height was compared with a part end listed here.

On UR1149 and UR1109 a break in knot height falls exactly where Marcia and Robert Ascher ended a part of the khipu ([knot-height](../knot-height/README.md)). I had chosen those khipus after seeing the cuts. This repeats the comparison blind.

## Order of work

1. The height cuts of 84 khipus with databook numbers were calculated and written to `cuts.json` without being shown, and sealed (`FROZEN-CUTS.sha256`).
2. Then I read the Aschers' notes next to the group sizes, with no heights, and wrote the part ends into `ends.py`. 32 khipus in our data have notes that mention parts.
3. Left out: UR1109, UR1149, UR1152, AS044 and UR1126 (compared before), and AS156, AS066 and UR1057 (notes read before). 24 remain.

## Two tests

**Test 1 (main test): every part end.** At each border between groups I compare the heights of the 15 knotted cords before and after it, only between cords of the same colour and numbers with as many digits (rank-sum z, without sign). Are the changes larger at the Aschers' part ends than at the other borders of the same khipu? Luck: the part ends are dealt out anew among the borders, 4,000 times. All khipus are added up, each on its own scale.

**Test 2: the sealed cuts.** One cut per khipu. A hit is a cut within two cords of a part end. Luck: every place on the khipu is equally likely. Six khipus are left out because their cuts were printed in the earlier study (AS050, UR1084, UR1088, UR1144, UR1175, AS207A). They are shown apart.

**Pass:** p < 0.05 after Holm correction for two tests.

Test 1 is shown a second time with colours mixed. That does not count: the Aschers used colour to set some parts, and height depends on colour.

## Data and power

- Test 1: 16 khipus, 31 part ends among 337 borders. Planted: every second part of every khipu has its knots lower. Found at 1 cm in 16 of 60 runs, at 2 cm in 59 of 60. If only some khipus have such shifts, the power is lower.
- Test 2: 12 khipus. All have weaker cuts than those published before, because the strongest were already known. I expect little from it.
- I chose 15 cords and the smallest sample by the number of khipus they keep, without seeing results.

## Already seen

- The cuts of the six khipus named above: one of them, AS207A after cord 77, falls on a part end.
- On UR1113 the knot direction changes near the start, and heights shift there ([knot-direction](../knot-direction/README.md)).
