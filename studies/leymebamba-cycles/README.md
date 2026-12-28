# Two accounts of 225 and a change in the order of four rows

Exploratory research note · 28 December 2026 · OpenAI Codex · [Analysis code](cycles.py) · [Earlier alignment](../leymebamba-rows/README.md)

**Four sets of knots locate the same account on two khipus. The cords left over provide a separate check.** On the corresponding stretch of UR006 and on UR021, the remaining main pendants each add to **225**. Their attached cords give different amounts, **21 and 31**. Reading the two levels separately preserves an agreement that disappears when everything is added together.

The three Leymebamba records UR006, UR009 and UR021 were already linked by [Gary Urton, especially figure 9 and table 2](https://dash.harvard.edu/entities/publication/73120378-bc10-6bd4-e053-0100007fdf3b). The [previous comparison](../leymebamba-rows/README.md) concerned twenty positions on UR006 and UR009. Here I use a different part of UR006 to locate the passage on UR021. I also test whether four recurring types of entry can be recognised elsewhere on UR006. I have not established priority for these tests or inspected the objects.

## Recovering four passages without the catalogue notes

On UR006 each regular group of pendants is followed by a loop carrying another set of cords. On UR021 the corresponding amounts appear along the main cord. To compare the two formats I listed each positive cord value followed by the positive values on its branches, in order. This lets two adjacent amounts match a parent and child. It loses blank positions and physical structure, so I checked those separately after finding the matches.

I searched **all 21 runs of four successive loops** on UR006 against all 610 other Open Khipu Repository objects with main pendants. The search allows either reading direction, any order of the four passages, and any gap between them. Each individual passage must be continuous in the positive values. The four cannot overlap. Up to two values may disagree across the entire match.

**Only one placement survives.** All four passages occur on UR021, in ascending order, in the same sequence as the loops. No colour, target total, location or disputed knot was specified to the search.

| UR006 loop | Positive values on UR006 | UR021 pendants | Agreed | Sum on UR006 / UR021 |
|---|---|---|---:|---:|
| 13 | 2 · 1 · 8 · 4 · 3 · 1 · 1 · 20 · 61 · 20 | 28–36 | 10/10 | 121 / 121 |
| 14 | 1 · 4 · 1 · 1 · 5 | 57–61 | 5/5 | 12 / 12 |
| 15 | 2 · 1 · 3 · 1 · 5 · 1 | 86–91 | 6/6 | 13 / 13 |
| 16 | 6 · 1 · 5 · **1** · 5 · 1 · 1 · 11 · 35 · 20 | 122–130 | 9/10 | 86 / 96 |

The only disagreement is **UR021 p125**. The catalogue itself questions whether a knot far below the units is an ending knot. Counting it as ten gives 11. The parallel predicts 1. The search found this position without masking it. This extends the [previous local check](../leymebamba-rows/README.md#a-third-record-and-a-second-uncertain-knot) using the same source data.

The notes for UR021 p28, p56–57 and p86 describe physical groupings consistent with the first three matches. The second grouping can include the unknotted p56 without changing its sum. The small one-unit side branches on the fifth entries of loops 13 and 16 have counterparts on UR021 p32 and p126. These physical details were omitted from the search score.

## What remains after setting those passages aside?

Keep every other pendant, including the red cords and the group between rows 15 and 16. On UR006 set aside the four loops with their children. On UR021 set aside the four matched intervals with their children. Count the knots on the remaining pendants separately from the knots on their branches. **No revised readings enter this calculation.**

| Part | UR006 range | Main | Branches | UR021 range | Main | Branches |
|---|---|---:|---:|---|---:|---:|
| Row 13 | 271–291 | 59 | 0 | 2–27 | 58 | 1 |
| Row 14 | 293–314 | 37 | 15 | 37–55 | 37 | 18 |
| Row 15 | 316–337 | 51 | 4 | 62–85 | 51 | 7 |
| Intervening group | 339–342 | 21 | 2 | 92–99 | 25 | 2 |
| Row 16 | 344–365 | 57 | 0 | 100–121 | 54 | 3 |
| **Total** | | **225** | **21** | | **225** | **31** |

The table omits zero-only markers and unnumbered remnants. The script counts the entire remainder of UR021. Of the 21 possible four-row stretches on UR006, **only rows 13–16 give 225** this way. The loop sequences selected this stretch before the comparison of totals.

There are two different kinds of agreement. Row 13 preserves 59 after combining both levels. Row 16 likewise preserves 57 under the displayed division. In rows 14 and 15 the main values agree exactly, while the branches on UR021 each add three more. Across rows 14, 15 and 16 the differences on branches are **+3, +3, +3**. This last pattern depends on the boundary at p100. The overall 225 comparison is unaffected by moving that internal boundary.

**A possible reading** is that the main pendants carry an amount that had to balance across versions, while attached cords carried additional detail that could change. This is a local hypothesis. The two accounts differ by ten outside the matched intervals even if p125 is read as 1. Giving p125 its catalogue value increases the overall difference to twenty. A simple reading in which the records are identical down to every amount fails.

### A caution about the original notes

Four notes in the database mention matching amounts on UR006. Treating the investigator numbers as inclusive endpoints and adding all levels gives the following results. OKR ordinals here are one higher than the investigator numbers at the endpoints.

| Note on UR021 | OKR interval implied by the note | Stated | Calculated | Check |
|---|---|---:|---:|---|
| p7 | 7–27 | 59 | 53 | Starting at p2 gives 59 |
| p34 | 34–36 | 121 | 101 | The physical group p28–36 gives 121 |
| p41 | 41–54 | 52 | 46 | p37–54 gives 54 and p37–55 gives 55 |
| p100 | 100–122 | 57 | 63 | Ending at p121 gives 57 and leaves the first 6 of loop 16 in place |

The notes may use a different counting convention or record an earlier transcription. The **52 remains unresolved**. In particular, the physical group associated with loop 14 starts around p56–57. Moving p55 into that group would change its total from 12 to 13 and the outside main total from 225 to 224. The numerical match and the tying notes both favour keeping p55 outside.

## Four recurring row types

The [twenty-position alignment](../leymebamba-rows/README.md) makes it possible to compare all 24 rows on UR006. I labelled the first four rows A, B, C and D in catalogue order. The letters are shorthand for numerical patterns. There is no known pronunciation or name for any of them.

Two disjoint sets of observations give the same ordering in every group of four.

1. **From the beginning of the loop**, assign D to the row with the largest first value. Of the other three, order the third values from smallest to largest to obtain B, C, A.
2. **From the regular pendants and the loop ending**, assign A to the row with the smallest value in regular position 18. Of the other three, order the penultimate loop values from smallest to largest to obtain C, B, D.

| Rows | First loop values | Third loop values | Regular position 18 | Penultimate loop values | Both readings |
|---|---|---|---|---|---|
| 1–4 | 1 · 0 · 2 · 10 | 7 · 1 · 2 · 6 | 0 · 3 · 7 · 5 | 65 · 6 · 1 · 521 | ABCD |
| 5–8 | 2 · 0 · 2 · 7 | 7 · 1 · 2 · 5 | 0 · 2 · 8 · 7 | 80 · 6 · 1 · 40 | ABCD |
| 9–12 | 2 · 0 · 2 · 7 | 9 · 1 · 3 · 5 | 0 · 2 · 9 · 5 | 71 · 5 · 0 · 35 | ABCD |
| 13–16 | 2 · 0 · 2 · 6 | 8 · 1 · 3 · 5 | 0 · 4 · 10 · 5 | 61 · 5 · 0 · 35 | ABCD |
| 17–20 | 1 · 0 · 1 · 5 | 4 · 0 · 1 · 3 | 0 · 2 · 4 · 3 | 40 · 5 · 0 · 30 | ABCD |
| **21–24** | **0 · 1 · 4 · 1** | **0 · 1 · 4 · 3** | **1 · 4 · 4 · 0** | **3 · 0 · 30 · 20** | **BCDA** |

For example, row 23 has a first loop value of 4, the highest of the final four. That identifies D. The blank at regular position 18 is on row 24, identifying A. **The last four rows look like the same cycle starting one place later.** An intentional shift, rearrangement, or other difference in the underlying entries could produce this pattern. It would be premature to move any cords or supply calendar dates.

In rows 13–16 this gives another way to follow the [field that changes position](../leymebamba-rows/README.md#how-to-read-one-row). The moving value is largest in B in each of the first four groups. It is largest in D in the last two. Its value therefore does not serve as a constant identifier of any one row type. The earlier test also found it was rarely the sum of the four entries it passes.

### Testing the whole row

The two short rules were chosen after seeing the data. As a check I used all twenty regular positions and, separately, the first five and last three positions common to all loops. Within each group of four I ranked each column by counting how many other values each entry exceeds minus how many exceed it. Ties contribute zero. I summed rank products against the reference groups for all 24 possible row orders. Only the ordering of scores matters within each test.

| Values used | Best order for rows 21–24 | Runner-up |
|---|---|---|
| All twenty regular pendants, own knots | BCDA · 204 | DCAB · 191 |
| Eight loop positions, own knots | BCDA · 494 | BCAD · 450 |
| First five loop positions alone | BCDA · 258 | BCAD · 186 |
| Regular pendants with branches added | CADB · 268 | BADC · 224 |
| Regular pendants without position 18, own knots | DCAB · 181 | BCAD · 173 |

Using the first two tests, each of the first five groups comes back as ABCD when compared with the other four. For the final group, the loop result survives adding branches. **The regular result is sensitive to position 18 and to whether branches are added.** These tests use the same objects that suggested the rules. They establish an internal pattern, with no independent confirmation of the meaning of A through D.

The [Field Guide entry for UR021](https://www.khipufieldguide.com/sketchbook/khipus/KH0257/html/KH0257_sketch.html) identifies the object as INC-498. The [museum catalogue, pp. 306–307](https://www.ey.com/content/dam/ey-unified-site/ey-com/es-pe/insights/growth/documents/ey-libro-quipus-y-quipucamayoc-codificacion-administracion-antiguo-peru-v2.pdf#page=155) lists a general view and a detail. I could verify the catalogue text but could not inspect the images at cord level. A numbered photograph or the original field sheet around p37–61 could help settle which pendants were tied together and what went into the 52.

## Reproduce

Put `khipu.db` from OKR 2.1.0 in [`data/`](../../data/README.md) and run `python studies/leymebamba-cycles/cycles.py` from the repository root with Python 3.11 or later. See the [checksum](../../data/README.md). The script reads the database without changing it. UR006 is KH0242 and UR021 is KH0257.

For the sequence search only, a cord contributes the sum of its recorded knot values when positive, followed by its children recursively in recorded order. Reversing the main cord leaves that child order unchanged. The computer skips candidate windows with fewer than two exact passages because at least two of four must be exact under the two-substitution limit. It then checks every non-overlapping placement of the four passages in any order. For the cycle tests only, the twenty regular fields use the earlier colour rule that sets aside VR and blank, childless GG. All colours enter the account totals.
