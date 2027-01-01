# UR055 and UR199: hundreds divided by three?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](blocks.py) · [Reproduce](#reproduce)

**No, on neither. But UR199 shares out round totals another way: down its columns, over seven rows.** The seven shares of one column are 33, 33, 33, 33, 33, 33 and 22, which make 220.

[A scan](../even-shares/README.md) had put both khipus high for numbers ending in 33, 34, 66 and 67.

## Why the scan was wrong

- **UR055** has no decimal numbers. Each cord carries four or five long knots of about seven turns, with no tens and units. Added up they often give 33 or 34. An earlier study (report 07 of *What the khipus add up to*) describes nine khipus of this kind.
- **UR199** repeats 33 in one white column. Next to it stand 22 and 44, so the step is 11 and not a third of a hundred.

## The blind test: sharing across a row

On UR190 the same neighbouring places add up to a full ten in section after section. I looked for such a block on 127 khipus with repeated rows.

| | Result |
|---|---|
| UR199, named in advance | Not found (p = 0.093). Cannot tell: a planted block is found there only 18 times in 60 |
| All 127 khipus | 4 below p = 0.05, 6 expected by luck; none passes after correction |

So dividing a total across the cords of a row, as on UR190, is not a common habit. The test would have caught about two in three khipus that do it.

## UR199, read down the columns

UR199 comes from Pachacamac. Its rows form four lists of seven: rows of five cords, rows of four, then the same again. Two of the rows of four lack the second cord. `~` marks a broken cord.

| List | Place | Seven rows | Sum |
|---|---:|---|---:|
| 1, rows of five | 1 | 4, 4, 4, 5, 5, 4, 4 | **30** |
| | 2 | 8, 8, 8, 8, 9, 7, 8 | 56 |
| | 3 | 33, 33, 33, 33, 33, 33, 22 | **220** |
| | 5 | 6, 6, 7, 8, 8~, 8, 7 | **50** |
| 1, rows of four | 1 | 2, 2, 4~, 3, 3, 3~, 3 | **20** |
| | 4 | 11, 11~, 22, 22~, 22, 11, 11 | **110** |
| 2, rows of five | 1 | 2, 3~, 3, 3, 3, 3, 3 | **20** |
| | 3 | 22~, 33, 22, 44, 33~, 30~, 33 | 217 |
| 2, rows of four | 4 | 11, 21, 11~, 22~, 12, 11, 22~ | **110** |

- **Seven of these nine columns add up to a full ten.** By luck it would be one (p = 0.000003). The other nine columns have an empty broken cord and cannot be added.
- **The white column repeats its totals.** It gives 220 and 110 in the first list, and 110 again in the second. The 217 would be 220 if the broken 30 was 33, like its neighbours.
- **Some shares are as even as they can be.** 30 in seven parts is five 4s and two 5s. In steps of 11, 220 is 20 steps, shared as 3, 3, 3, 3, 3, 3, 2, and 110 is ten steps, shared as 1, 1, 2, 2, 2, 1, 1.

I saw this only after the test, and chose the direction because it fitted. [A blind test on 114 other khipus](../shared-columns/README.md) shows that it is not common.

## What this means

UR199 records round amounts divided over the same seven entries, list after list. The white cords go up in steps of 11. The khipu does not say what the entries or the steps are.

## Limits

- 52 of the 126 cords of UR199 are broken. Only two of the seven full-ten columns are whole; in the others broken cords are used as read.
- 21 and 12 in the last white column do not fit the steps of 11. Together they make 33, so the total still comes out.

## Best next step

See [shared-columns](../shared-columns/README.md).

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. The blind test had 120 khipus before. No conclusion changes.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/shared-blocks/blocks.py outline known power test after
```

It takes about 20 seconds and uses six processor cores. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: cord tables in `data/maestro_cuerdas.csv`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 07.
