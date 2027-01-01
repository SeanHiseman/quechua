# Rules: which khipus share a total out as evenly as whole numbers allow?

Written 31 December 2026 by Claude Code, before the test was run on any khipu except the three known cases.

The Aschers noticed that some khipus divide a total into parts that are as equal as whole numbers allow: 360 in seven parts as four 51s and three 52s (AS156), 100 in six as two 16s and four 17s (AS161, here UR1161), 50 in eight as six 6s and two 7s (AS066). These three set the rule and stay out of the count.

## What counts as a run

At least three cords, each 5 or more, that differ by at most 1 and are not all equal. No broken cord. The cords are

- neighbours in a group, or
- in the same place and colour, group after group, or
- two or more whole groups in a row, passing over single cords (AS066 needs this: its totals sit in the middle of the groups).

The longest runs are taken. The same run counts once per khipu. One khipu per family of copies: the one with most runs.

## Two tests

1. **Full ten.** The sum of the run ends in 0. Luck: the last digits come from 421 pairs of neighbours that differ by 1 and belong to no run. Halving a full ten cannot give such a pair, so they are free of the effect. As a second check all runs of one khipu are moved by the same random digit.
2. **Recorded.** The sum is the number on some other cord of the khipu. Luck: how often the sums of runs one or two higher or lower are recorded there.

**Pass:** p below 0.025 (two tests). Test 1 must also have p below 0.05 in its second check. Single khipus: Benjamini-Hochberg at 5%.

If both pass, sharing out evenly is a habit found beyond the three known khipus. If one passes, the hits are candidates to look at. If neither does, it is rare.

## Data and power

74 khipus with 139 runs. Expected by luck: 10.4 full tens and 33.8 recorded sums.

| Runs that are true shares | full ten found | recorded found |
|---:|---:|---:|
| 5% | 39% | 31% |
| 10% | 92% | 71% |
| 20% | 100% | 100% |

## Already seen, and changed before the test

- The first version found AS066 only in part and compared sums only within runs of the same smaller number. It could hardly have found anything (21% of tries when a fifth of the runs were true shares), so I replaced the comparison. I had seen counts of runs and luck expectations, but no hits outside the three known cases.
- Numbers of many khipus from earlier studies here, but not such runs.
- AS066 belongs with AS059 to AS067, which may work alike. If hits come from those, I will say so.
