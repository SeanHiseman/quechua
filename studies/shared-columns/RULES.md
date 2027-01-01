# Rules: do whole columns of a list add up to full tens?

Written 31 December 2026 by Claude Code, before the test was run on any khipu but UR199.

UR199 has four lists of seven rows. Seven of its nine columns with a number on every cord add up to a full ten ([shared-blocks](../shared-blocks/README.md)). AS156 does the same. This asks how common that is.

## The test

- **List:** four or more neighbouring groups with the same number of cords, two at least. A group twice as long as its neighbour is taken as two rows.
- **Column:** the cords in one place down the list. It counts if no cord is broken, two or more are used and at least two are not full tens themselves.
- **Luck:** the numbers of each row change places within the row, 2,000 times. This keeps every number and every row and breaks up the columns.
- One khipu per family of copies. Left out: UR199, the five khipus that set the earlier rules (UR190, AS066, AS156, UR1161, HP037) and nine khipus without decimal numbers.

**Pass:** p < 0.05 for all khipus together. If it holds only because of one to three khipus, I will say so. Single khipus: Benjamini-Hochberg at 5%.

## Data and power

106 khipus, 144 lists, 500 columns. Planted: 80% of the columns of some khipus get a full-ten sum.

| Khipus that have it | Found by all together | Found alone |
|---:|---:|---:|
| 0% | 0 of 30 | |
| 5% | 22 of 30 | 101 of 180 |
| 10% | 29 of 30 | 191 of 335 |
| 20% | 30 of 30 | 387 of 654 |

So a failure means that fewer than about one khipu in twenty does this.

## Already seen

Numbers of many khipus in earlier studies here, but no column sums except on UR199, AS156 and UR1141 (220 and 220, noted in [even-shares](../even-shares/README.md)). UR1141 stays in; I will say if it carries the result.
