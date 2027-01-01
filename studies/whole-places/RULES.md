# Rules: are jumps in knot height as deep as whole decimal places?

Written 1 January 2027 by Claude Code, before any depth was compared with a spacing, apart from counting how many jumps are at least half a place deep.

On UR1149 the knots jump by about one decimal place between passages, and one passage seems to leave the place for ten thousands empty ([total-rows](../total-rows/README.md)). If that is common, a jump shows how much room the maker left for large numbers.

## Data

- **Spacing:** the median distance from one decimal place to the next on the same cord, for each khipu.
- **Sudden jump:** the ten knotted cords before and after a place lie at different heights in at least nine pairs in ten, by 2 cm or more. Only the same decimal place in numbers with as many digits is compared. Every cord of every khipu is searched. Jumps are at least ten knotted cords apart.
- One khipu per family. Left out: UR1149, which raised the question, and HP037.
- Found: 207 jumps on 112 khipus. 96 of them, on 67 khipus, are at least half a place deep. Only these count.

The [earlier study](../knot-height/README.md) gave one best cut for each of 81 khipus. Only 21 of 75 measurable ones are at least half a place deep, too few for a test. They are shown, not counted.

## Two tests

1. **Whole places.** Does the depth lie within a quarter place of a whole number of places? Without a liking for whole numbers, half of the jumps do, or fewer, because deeper jumps are rarer.
2. **Room for larger numbers.** Do the knots sit lower on the side with the larger numbers? I compare the number of digits of the largest number among the 20 knotted cords on each side. Where both are the same, the jump is left out (50 jumps on 37 khipus remain). Without a link, half agree.

Each khipu counts once, with the average of its jumps. Luck: a coin for each khipu, 10,000 times. One-sided.

**Pass:** p < 0.05 after Holm correction for two tests.

| Test 1 | Test 2 | Reading |
|---|---|---|
| passes | passes | A jump shows room left for larger numbers. |
| passes | fails | Passages are shifted by places, but not because of the numbers on them. |
| fails | passes | Larger numbers pull the knots down, but not by whole places. |
| fails | fails | The idea from UR1149 does not hold in general. |

## Power (200 runs each, as found in 100)

| Jumps that are whole places deep | 0% | 25% | 50% | 75% |
|---|---:|---:|---:|---:|
| Test 1 | 0 | 2 | 67 | 100 |
| Test 1, other depths spread evenly | 0 | 4 | 74 | 100 |

| Jumps with knots lower beside larger numbers | 50% | 60% | 70% | 80% |
|---|---:|---:|---:|---:|
| Test 2 | 2 | 24 | 76 | 98 |

If test 1 fails, whole places may still explain a quarter of the jumps.

## Changed while building, before any result

Two other versions of test 1 compared each khipu with the spacing of another khipu, or with stretched depths. With nothing planted they found an effect in 23 to 46 of 100 runs in a hard case. They were dropped.

## Already seen

- The shifts in centimetres of UR022, QU011, QU013, UR1109 and UR199, but not their spacing. The tests are repeated without them.
- Heights row by row on UR1149 only.
