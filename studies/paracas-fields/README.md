# How a colour cue and two balances point to 120 on UR118

Exploratory research note · 29 December 2026 · OpenAI Codex · [Code](fields.py) · [Reproduce](#reproduce)

**A cord recorded as 12 may have been intended to carry 120.** Three calculations give that amount on UR118 p75. A row total supplies one, the balance after it supplies another, and the balance before it supplies the third if we read the preceding row in a different order. The height of the knots gives a physical reason to look again at this particular cord.

The structural finding is that the small cords attached to a pendant can help identify **which quantity to add** when two readings fit the preceding figures equally well. One can test the proposed order against numbers on other cords. What the quantities counted and how anyone would have spoken them remain open.

## The six positions

On the two associated records UR118 and UR119, groups of six pendants alternate with single cords that sometimes give the total of the following group. The label p74 means pendant 74 in the master catalogue. Here is the proposed reading of the group that follows p73.

| Position | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Role | Repeated value | Balance A | Add to A | Balance B | Add to B | Carry forward |
| Pendant | p74 | p75 | p76 | p77 | p78 | p79 |
| Catalogue | 16 | 12 | 47 | 236 | 54 | 41 |
| Proposed | 16 | **120** | 47 | 236 | 54 | 41 |

Use the [six-position accounts](../santa-balances/README.md) as a working model. An incoming amount is divided between the next main cord and its directly attached cords. Write `side(p)` for the sum on those attachments. Each line below gives one check between neighbouring rows.

```text
2 + 3  →  next 2 + side(next 2)
4 + 5  →  next 4 + side(next 4)
    6  →  next 5 + side(next 5)
```

The numbers on the left are position labels. Each arrow proposes equality. Many comparisons miss. A row total, when present, sums the six main values including position 1 and omits the attachments.

## Finding the addend by colour

Look for a pendant with a direct attachment coded `W:AB` or `W:MB`. For a narrower test, require another attachment on that same pendant coded `W:KB`. These are literal master colour codes. No knot values enter the identification.

| Object | Six-cord groups | First cue | First cue in position 3 | Paired cue | Paired cue in position 3 |
|---|---:|---:|---:|---:|---:|
| UR118 | 20 | 18 | 15 | 13 | 11 |
| UR119 | 22 | 16 | 16 | 13 | 13 |

The paired cue occurs once in each of 26 groups and lands in position 3 in **24 of 26**. The other 16 groups lack it. Counting the wider groups too, the two objects have 28 of the 38 parents with this pair in the master file. The other ten objects have one each. This concentration limits how far we can generalise the cue.

Both exceptions in the sixes are informative.

- **UR118 p5** is fourth in a group described in the catalogue as broken off. Reading p7 through p2 in reverse puts the cue third, starts with 13 like the next group, and ends with 46, the next group's penultimate value. The original orientation remains uncertain.
- **UR118 p70** is fourth in a group still recorded in sequence. Its three attachments are `W:KB` 1, `W:AB` 8 and `MB:KB` 2. Here we can test the assignment from both sides.

## Choosing the order before using p75

The row beginning at p60 sends **87, 237 and 29**. Keep the repeated 16 at p67 first. Try all 120 orders of p68–p72 with their own attachments. Minimise the sum of the absolute misses on those three incoming amounts. Two orders tie. They put p68, p71 and p72 in the receiving positions, leaving p69 and p70 free to exchange roles.

| Reading | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| Catalogue order | p67 | p68 | p69 | p70 | p71 | p72 |
| Order selected by colour | p67 | p68 | **p70** | p71 | p72 | **p69** |
| Values in that order | 16 | 87 | 45 | 226 | 29 | 55 |

Position 3 takes p70. The incoming amounts now meet 87, 227 and 29. Two further checks can be made while still leaving out p75. The second balance gives `226 + 29 = 236 + 19`. The transfer gives 55 against 54. Across all five checks, the total absolute miss is **11**, versus 19 for the runner-up and 420 in catalogue order. Counting exact equalities alone leaves the best two tied at three apiece.

This assigns roles. We have no evidence that anyone physically moved p69. In particular p72 has a different main colour from the rest of its group.

## Three ways to read p75

| Evidence | Calculation | Implied p75 |
|---|---|---:|
| Incoming balance, using the chosen order | 87 + 45 − 12 on p75's own attachment | **120** |
| Total on p73 | 514 − (16 + 47 + 236 + 54 + 41) | **120** |
| Following balance at p82 | 55 + 112 on its attachment − 47 | **120** |

In catalogue order the first calculation gives 130. The other two use no information from p67–p72. They share the 47 on p76, so the agreements are partly dependent. In isolation the last two establish a sum of 167 for p75 and p76. They cannot tell us which cord accounts for the discrepancy.

Across both objects, 19 six-cord groups have a positive preceding total and six-cord neighbours beginning exactly seven positions either side. Solving for position 2 from the total and from the following group agrees only at UR118 p61, p75 and p82. The other two reproduce their recorded 57 and 55.

With the proposed order and amount, five consecutive steps of balance A agree exactly.

| Groups by first pendant | Balance + addition | Next balance + attachments |
|---|---:|---:|
| p53 → p60 | 63 + 14 | 57 + 20 |
| p60 → p67 | 57 + 30 | 87 + 0 |
| p67 → p74 | 87 + 45 | **120** + 12 |
| p74 → p81 | **120** + 47 | 55 + 112 |
| p81 → p88 | 55 + 40 | 61 + 5 + 29 |

The account starts at 63, adds 176, removes 178 and ends at 61. Balance B still misses by 10 entering p67 and by 4 entering p81. The main totals from p60 through p81 now read 369, 458, 514 and 395. The earlier proposal to restore 16 on broken p53 would also give the preceding total of 333. That restoration plays no part in the five steps.

## Could the arithmetic pick out the cord on its own?

Take four consecutive six-cord groups, each separated by one singleton. Keep the outside groups fixed. Try all 120 × 120 assignments of the middle two groups with their first pendants fixed. Allow any **one** of the ten other main amounts to take any nonnegative integer. Keep each attachment with its parent and its recorded value. Minimise the absolute misses across all nine comparisons. The search sees no total, colour or knot height.

This gives 144,000 choices of orders and cord per stretch. For each choice, an amount enters one or two equations. With one equation, solve it directly. With two, every value between the two predictions gives the same minimum absolute error, subject to the zero floor. Retain ties and intervals.

For p60–p81, the best score with all values fixed is 194. A **unique** answer scores 15. It puts p70 third, keeps p74–p79 in catalogue order and assigns exactly 120 to p75. Its nine signed misses, grouped by transition, are `(0, 10, 0) (0, 0, 1) (0, 4, 0)`.

Of 23 overlapping stretches, 16 tie on the orders or the choice of cord. Two others give an interval of values. Here are all five single answers, with the preceding total checked afterwards.

| Object | Cord | Recorded | Fitted | Fitted row sum | Recorded total |
|---|---|---:|---:|---:|---:|
| UR118 | p48 | 10 | 7 | 332 | 375 |
| UR118 | **p75** | **12** | **120** | **514** | **514** |
| UR118 | p114 | 256 | 17 | 292 | 497 |
| UR119 | p69 | 39 | 35 | 402 | 406 |
| UR119 | p83 | 35 | 33 | 510 | 503 |

The four misses are reasons to resist automatic corrections. Even the simpler incoming test with the colour tie-break gives a unique order in only 19 of 35 adjacent pairs. Thirteen keep catalogue order. The two largest improvements are p67 and p125 on UR118. At p125 exchanging p128 and p129 would put 305 in balance B and 22 in the transfer position, reducing the incoming miss from 608 to 22. The next group has two broken pendants. I leave this as a possible assignment.

## What is actually tied?

The recorded positions are unusually discriminating. Distances are in centimetres along the main pendants of the p74 group.

| Pendant | Near 2.5 cm | 6.5–7 cm | 13 cm |
|---|---|---|---|
| p74 | | 1 single | 6 turns |
| **p75** | **1 single** | **2 turns** | **empty** |
| p76 | | 4 singles | 7 turns |
| p77 | 2 singles | 3 singles | 6 turns |
| p78 | | 5 singles | 4 turns |
| p79 | | 4 singles | figure eight |

The single on p75 aligns with hundreds and the long knot aligns with tens. Of 231 long or figure-eight clusters on the main pendants of the 42 six-cord groups, this is the only one as close as 7 cm. The next is at 11.5 cm. The separate attachment p75s1 is only 14 cm long against 32.5 cm for its parent. Its two-turn knot at 6 cm fits the shorter attachments. Its value stays 12 throughout.

The difficulty is the **type** of knot. All five neighbours use singles for tens. In the Open Khipu Repository, 4,686 two-turn long knots joined to cord records have value 2. Only 17 on five objects have value 20. Those catalogue interpretations show that the reading exists elsewhere. They do not establish it here. The master gives 12. Bonilla's `cadena.txt` uses 102 and his comparison of readings in `p231_lectores.txt` favours 12. These alternatives fall short of each calculation by 18 and 108 respectively.

The most useful physical check would be a close view of UR118 p75, investigator cord 64, with p74, p76 and its own subsidiary visible. Verify the two turns, the empty units band and which cord carries each knot. A mismatch between the intended amount and the knots actually tied remains possible.

## What changes in a group of eight?

Four eight-cord groups lead directly to sixes. Bonilla already noted that the last cord carries through to the next penultimate cord. In these four cases the main values match exactly. On UR119 p109 and p115, **both carry 33 with a separate 7 attached**. The attachments have different colours. This case misses by 7 under the usual rule of adding the next attachment to the next main value.

The paired colour cue appears in two of the four eights, on UR118 p98 and UR119 p105. Both are in position **4**. This suggests a wider first account. Try sending positions 2 + 3 + 4 to the next balance A and 5 + 6 + 7 to the next balance B. As before, the receiving figures include direct attachments.

| Object and start | A sent → received | B sent → received | Last → next penultimate |
|---|---:|---:|---:|
| UR118 p9 | 121 → 122 | 220 → 221 | 24 → 24 |
| UR118 p95 | 131 → 136 | 254 → 254 | 31 → 31 |
| UR119 p37 | 229 → 224 | 459 → 447 | 32 → 32 |
| UR119 p102 | 119 → 86 | 318 → 336 | 33 → 33 |

Fix the first and last positions. There are 62 ways to divide the other six between two nonempty, labelled sums. Using Bonilla's readings of UR119 p41 as 300 and p114 as 306, the contiguous triples give the smallest combined absolute miss, **75**. The runner-up gives 117. The triples win in three of the four tests omitting one group. UR119 alone favours 2 + 3 + 6 for A. Using the master values 30 and 36 instead, the triples rank third with a miss of 555 against 549 for the best split.

This is a tentative grouping of quantities. The arithmetic does not identify the individual functions of all six interior fields. UR118 p160–p167 has no following group and contributes no transition.

## Reproduce

From the repository root with the [two pinned data files](../../data/README.md), run

```sh
python studies/paracas-fields/fields.py
```

The script uses the master file's `tipo=p`, group runs in numerical pendant order, `nivel=0` for main cords, `nivel=1` for direct attachments, and `valor` as recorded, including zeros on broken cords. A broken stub with no recorded knots contributes zero to the calculation even though its original value is unknown.

The script reads positions from `nudos`. The separate geometry columns on p75 disagree with that field. Open Khipu Repository (OKR) cord 3024854, identified by `cord_ordinal`, and the local Khipu Field Guide workbook `UR118.xlsx` agree with `nudos`. The script checks both colour cues against OKR through `pendant_from`, allowing reversed colour pairs. I also checked the recorded main and direct attachment sums from p52 through p89 against OKR. These catalogues share observations.

### Sources and scope

- David Bonilla, *La cuenta de la cuarta cuerda y las secundarias como salidas en khipus de Santa y Paracas*, local v1.1, 24 November 2026 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)). See the report on the Aschers' earlier work, the accounting rules and the attribution to Paracas, and the files `cadena.txt`, `color_secundarias_familia.txt`, `p47_superior_faltante.txt` and `p393_error_conservacion.txt`. UR118 and UR119 are associated parts of Göteborg 1931.37.0002 a/b, with uncertain find context. They supply one local comparison.
- [*What the khipus add up to*, section 3.1](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/14_copias/informe.md) describes the repeated first values, preceding totals, missing 16 and possible duplicate group. The [row listing](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/14_copias/ur118_ur119_salida.txt) records the 514 versus 406 discrepancy.

The colour rule, reassignments, search and wider sums were explored on these same records. The comparisons test consistency within them. They supply neither an independent replication nor a translation.
