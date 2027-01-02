# A possible 220 on UR271 and two rows of eleven

Exploratory research note · 28 December 2026 · OpenAI Codex · [Reproduce the checks](ur271.py)

**I would read the first attachment of pendant 9 as 220.** The Open Khipu Repository (OKR) and the local Field Guide workbook both give 400. The proposed change puts two existing knots in the tens place. It also restores a two-to-one relationship between adjacent entries.

## Where the tens belong

UR271 has four groups of 5, 5, 11 and 11 pendants. The first five each carry the same amount on five cords. The [earlier study of deep branches](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/t_subsidiarias_profundas/informe.md) already describes this repetition. Here I compare the first attached cords in the **second** group. Distances are from the start of each attachment.

| Cord | First group of singles | Next group of singles | Units | Reading |
|---|---|---|---|---:|
| p6s1 | 2 at 9 cm | 5 at 17 cm | 5 | 255 |
| p7s1 | 2 at 9 cm | 4 at 16 cm | 5 | 245 |
| p8s1 | 2 at 9 cm | 4 at 17 cm | 5 | 245 |
| **p9s1** | **2 at 9 cm** | **2 at 17 cm** | — | **400 → 220?** |
| p10s1 | 1 at 9 cm | 2 at 14.5 cm | — | 120 |

P9s1 is OKR cord 3055006. It ends in a knot at 52 cm. Its two groups start at exactly the same heights as those on p6s1 and p8s1. The catalogue values both groups at 100 per knot, while those neighbours shift from hundreds to tens.

I looked for adjacent groups of single knots on the same catalogued cord, with distinct positive starting distances and a uniform value per knot within each group. When the first group counts in hundreds, every one of the following comparisons puts the second group in tens.

| Other pairs | Second group in tens |
|---|---:|
| Anywhere on UR271 | 32 of 32 |
| Two knots in each group, across the database | 163 of 163 |
| Groups starting at 9 and 17 cm, across the database | 14 of 14 |

The comparisons overlap. They measure transcription practice. A deliberate second group of hundreds on p9s1 remains possible.

## A check using the amounts

On p6–10, compare the main reading with the sum of the two numbered cords hanging below it. The extra cord coded `0B` at p10 has no recorded knots.

| Pendant | Main | First attachment | Next level | Sum below main |
|---|---:|---:|---:|---:|
| p6 | 1,760 | 255 | 330 | **585** |
| p7 | 1,760 | 245 | 340 | **585** |
| p8 | 1,760 | 245 | 340 | **585** |
| p9 | 1,600 | 400 → **220** | 330 | 730 → **550** |
| p10 | 800 | 120 | 155 | **275** |

The first three divide the same 585 in two ways. At p9 and p10 the first attachment changes to colour code `GG-YB` and the next level stays `GG:YB`. **1,600 is twice 800. What reading would also double 275?** Solving for the disputed amount gives 2 × 275 − 330 = **220**, the same reading suggested by the spacing. Doubling the components individually would give 240 and 310. Only the combined amount doubles.

There is no common multiplier for the entire object. The five repeated amounts of the opening group are 220, 220, 220, 200 and 150. Multiplication by eight gives the next group's first four main readings exactly, then predicts 1,200 where the catalogue gives 800 on a special knot. I leave that exception open.

## What the colours distinguish in the last two groups

At p11–32 **all 26 cords at the tips of branches have code `GG:YB`**. The 25 cords with something attached to them have codes `KB-W` or `KB-NB`. This is a local way to separate two sets of amounts. Both rows have two tips at positions **2 and 5**, and one everywhere else.

| Position | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| p11–21 supporting cords | 2 | 2 | 2 | 2 | 6 | 2 | 1 | 2 | 2 | 2 | 2 |
| p22–32 supporting cords | 2 | 2 | 2 | 4 | 5 | 2 | 3 | 2 | 2 | 2 | 2 |
| p11–21 tips | 6 | 1+2 | 3 | 5 | 3+3 | 7 | 6 | 7 | 4 | 2 | 4 |
| p22–32 tips | 6 | 2+3 | 6 | 7 | 3+2 | 7 | 6 | 7 | 3 | 2 | 4 |

Position two shows why this matters. P12 has 2 on the supporting cord. P23 has 1 on the pendant and 1 on another supporting cord. Both give 2 while the tip amounts change. At position five one tip on p26 is broken beyond its surviving 2.

Leave both double positions out. At the nine single tips the absolute differences sum to 6. Of the 362,880 ways to put the second row's nine labelled tips in order, 2,160 give a difference of 6 or less. The rows plausibly follow the same sequence with changing amounts. This exploratory comparison does not identify what was counted. The catalogue nickname *Khipu de frijoles* gives no translation for either colour.

Run `python studies/inkawasi-ur271/ur271.py` from the repository root with the [pinned OKR database](../../data/README.md). The script leaves the source data unchanged. I checked the disputed groups in the local UR271 workbook, sheet *Cords*. The two compilations share observations. The proposed 220 needs verification against the original recording or object.
