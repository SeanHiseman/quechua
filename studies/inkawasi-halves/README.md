# Do some figure-eight knots at Inkawasi count as halves?

Exploratory research note · 28 December 2026 · OpenAI Codex · [Code](halves.py) · [All 26 row totals](rows.csv)

On UR270 pendant 64 the ordinary decimal knots give **185**. Its attached cord gives **35**. Each has a further figure-eight knot lower down. On a second khipu, UR278, the corresponding pendant gives **221**. If each lower knot contributes the same amount, it contributes **half a unit**.

> 185 + ½ and 35 + ½ together make 221.

This example needs no change to the number of turns in any knot. Adding both lower knots as ones gives 222. Leaving both out gives 220. A shared adjustment of one across the pair would also work. Other rows help distinguish these readings.

![Measured knot positions on the two cords and their counterpart](positions.svg)

The proposed reading recovers **two subtotals of 1,180½ and 324½**, their combined **1,505** and three missing amounts. The subject and unit remain unknown. Even if the arithmetic holds, we cannot tell whether the lower knots recorded fractions, corrections or another quantity converted at two to one.

## What is new here?

The [earlier Inkawasi study](../inkawasi-adjustments/README.md) and the downloaded [integrated account](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/29_lectura_incahuasi/lectura.md) supply the comparisons. Each of nine main cords on UR270 has an attached cord. The two numbers at one position often add to the number on one cord of UR278. The two columns also have totals of their own on the A and B records. The numerical links and the use of these parallel records to estimate losses are prior work.

The change here is to give certain low figure eights a common numerical weight and test both ways of adding. This leads to a different identification of a disputed row and two revised estimates for lost amounts. I used only the local data. I have not established priority or examined the objects.

## How to read the knots

I use one-based Open Khipu Repository (OKR) pendant numbers. The first attached cord of p64 is p64s1. Distances are measured from the start of each cord. Keep the catalogue values except for the following tests.

1. Locate the usual units position in a row by taking the median starting distance of the first units knots that are long knots. Measure pendants and first attachments separately. On summary records use the five nearest such pendants by ordinal, breaking ties towards the smaller ordinal.
2. Count a figure eight as a candidate half when it follows another units knot, or when it starts at least 2.5 cm below the usual units position. A figure eight in the usual position on its own still counts as one. A further long knot retains its recorded value.
3. If there is a gap of more than 10 cm **between units knots**, keep the more distant knots separate from this sum. This is a second hypothesis. It does not identify what those knots do.

For example, on UR270 p39s1 and p40s1 the catalogue gives **61** on each. Both have six tens. Their figure eights are at **17.5 and 25.5 cm** against a reference of 17.75 cm. The proposed readings are **61 and 60½**. This is a test of location even where no other units knot survives.

The cutoffs are exploratory. I chose them after looking at the measurements and the discrepancies. The 10 cm test affects UR270 p67, p71 and p72s1 in the damaged row below, and UR278 p196 in the row of 1,939. It leaves a lone long knot at 31.5 cm on UR270 p48 in the account.

## A row that distinguishes 1,505 from 1,506

The [earlier predictions, especially 31–32](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/paquete_revision/en/verifiable_predictions.md) ask if UR278 p232–240, catalogued sum 1,507, duplicates the earlier row of 1,506. **None of the nine positions agrees** with p10–18 in order. There is a better candidate later in the account.

On UR270 take p64–72 and their first attachments. Set aside the three pairs containing breaks. Of the 26 nine-pendant groups on UR278, only p232–240 agrees at all six surviving positions under the proposed rule. No other group matches even one of those six in place. The earlier work already pointed to this alignment, so this checks its specificity on the same data.

| UR270 | Main | Attached | UR278 | Catalogue | Proposed sum |
|---|---:|---:|---|---:|---:|
| p64 | 185½ | 35½ | p232 | 221 | 221 |
| p65 | **193½** | 83 | p233 | 277 | 276½ |
| p66 | 138 | **21½** | p234 | 160 | 159½ |
| p67 | 121 | 24 | p235 | 145 | 145 |
| p68 | 116 | 25 | p236 | 141 | 141 |
| p69 | **161** | 36 | p237 | 197 | 197 |
| p70 | 121 | 26 | p238 | 147 | 147 |
| p71 | 66½ | 43 | p239 | 110 | 109½ |
| p72 | 78 | 30½ | p240 | 109 | 108½ |
| **Total** | **1,180½** | **324½** | | **1,507** | **1,505** |

The three bold entries are differences, not surviving knots. The integer estimates in the integrated account were 194, 22 and 161. The new reading makes two checks possible.

* **Across the row.** UR278 has four extra figure eights, at p233, p234, p239 and p240. Its total is 1,503 plus four marks. UR266 p127, UR275 p103 and UR269 p144 each carry 1,505. UR275 p104–105 then give **47 and 1,458**. A possible reading is “Of 1,505, set aside 47. The remainder is 1,458.”
* **Down the columns.** The eight surviving attachments add to 303. UR273A p54 has 324 and a lower figure eight, leaving **21½** for the missing p66s1. This is also 159½ − 138. The seven surviving main amounts add to 826. UR273B p88 has 1,180 and a single figure eight at 29 cm, against a local reference of 19 cm. That leaves **354½** for the two lost mains, exactly 193½ + 161. The split between them requires UR278.

These checks are related. Once the row and one column balance, the other column is constrained. The three occurrences of 1,505 may also be copies.

**Weak points.** The figure eight on UR278 p234 starts at 19.5 cm on a 20 cm cord. If it is an end knot with no numerical role, the row falls to 1,504½. On UR270 p67 the last two knots start at 34.5 and 36 cm after a figure eight at 19 cm. On p71 and p72s1 the last knots are at 42 and 46.5 cm. Keeping the distant knots in the sum leaves only three of the six complete pairs equal. The half-unit argument at p64 survives either choice.

**A possible continuation.** The very next UR270 pendant, p73, changes from white to brown and carries 1,720. Its first attachment carries 175, giving **1,895**. The next nine UR278 pendants, p241–249, give 1,898 with six candidate marks, also **1,895** under the rule. The attachment is broken, p244 has two candidate marks, and the next UR273 pair gives only 1,695. I would keep this as a lead.

## Can the earlier rows tell us what a mark is worth?

Call its value *x*. Take the five rows from the [previous alignment with UR274](../inkawasi-adjustments/README.md#why-line-up-these-entries) without moving any of them. Add just the nine first attachments on UR270 and compare with A. The nine main pendants still give the B amounts exactly.

| UR270 starts at | Attachments as catalogued | Proposed expression | UR274A | Value of *x* needed | Both parts with *x* = ½ on UR270 |
|---|---:|---:|---:|---:|---:|
| p1 | 453 | 453 | p32 · 453 | Any | 1,653 |
| p18 | 608 | 606 + 2*x* | p39 · 607 | ½ | 1,939 |
| p27 | 450 | 445 + 5*x* | p42 · 447 + *x* | ½ | 1,849½ |
| p36 | 593 | 589 + 4*x* | p45 · 591 | ½ | 1,891 |
| p46 | 673 | 670 + 3*x* | p49 · 671 | **⅓** | 2,246½ |

At p46 the half reading misses by ½. The parallel UR273A p48 reads 671 + *x*, which fits, but it would be misleading to replace the failed comparison. On the following row, UR270 p55–63, the corresponding UR274 cords are broken and blank. The attachments give 507 + 3*x* against 508 + *x* on UR273A p51. This again requires ½, giving 508½ + 1,256 = **1,764½** on UR266 p124. UR273A disagrees with the rows starting at UR270 p18 and p36 by 105 and 12 respectively.

The **1,939** row also works position by position. All nine pairs at UR270 p18–26 agree with UR278 p196–204. In the first position, 215 + 85½ = 300½. In the third, 150 + 57½ = 207½. The other seven are whole numbers.

**One loss I would leave unresolved.** UR270 p27–33 agree with UR278 p205–211. At the next position, 30 + 32 predicts **62** for broken UR278 p212. Subtracting the surviving 1,813 from the proposed total of 1,849½ instead gives **36½**. The last position explains the conflict. UR270 supplies 124 + 48 = 172 where UR278 p213 reads 197½. Neither prediction can reconcile both versions on its own.

**A consequence for the two adjustments.** The earlier difference of 112 stands. The second equation becomes **1,849½ − 70 = 1,779½** on UR266 p113 and UR275 p91. UR275 p90 instead has a surviving 1,780 with no units knot, and is broken. The apparent repetition at p90–91 is less secure under this reading. Similarly, the two apparent 448s on UR273A differ in construction. P33 ends in a long eight. P40 ends in a long seven and a separate figure eight.

## Which reading works best?

I compared every nine-pendant group on UR278 with every main amount on UR266. Each row scores at most once. For any two expressions of the form *a* + *bx*, they either agree for all weights, never agree, or agree for one weight. The script solves every such equation exactly for weights from zero to one.

Under the stated position and gap rules, **11 rows match for every weight**. Only three weights add any rows. Zero adds p118, ¾ adds p232 by matching 1,506, and **½ adds p151, p180, p196 and p232**. All 15 half-weight matches are in order. Eleven rows remain unmatched. The extra matches at p151 and p180 include broken pendants.

Two other checks use the five attachment sums above and 42 individual comparisons where none of the three cords is marked broken. These compare UR270 starts 1, 18, 27, 46, 55 and 64 to UR278 starts 180, 196, 205, 214, 223 and 232.

| Reading | UR278 totals found on UR266 | UR270 attachment sums matching UR274A | Individual pairs matching UR278 |
|---|---:|---:|---:|
| Catalogue throughout | 11/26 | 1/5 | 31/42 |
| Set distant knots aside, keep all other ones | 11/26 | 1/5 | **35/42** |
| Also omit every candidate mark | 12/26 | 1/5 | 32/42 |
| Instead omit only figure eights after another units knot | **15/26** | 2/5 | 30/42 |
| Count candidate marks as halves | **15/26** | **4/5** | 33/42 |

The fourth reading ties on row totals but trades the 1,505 match for a match at p118. The second reading does best on individual entries. For example, 178 + 59 and 153 + 48 give 237 and 201 on UR270. Their counterparts on UR278 become 237½ and 200½. The row balances while the individual entries disagree. These tests overlap and were designed after inspection. They give no probability of decipherment.

Moving the height cutoff to 2 or 3 cm, or keeping all distant knots, reduces 15 matches to 14 in each case. **The 1,505 row total survives all three changes.** Its six individual agreements depend on treating distant knots separately. The 1,939 reading depends on both the position of the first figure eight on UR278 p196 and setting aside the second.

### Can we recognise the same distinction without adding the amounts?

If the marks are halves, an odd number across a pair should give an odd number on the summary. Two halves should give a whole. Count only the marks at the same 42 positions. **12 of 14 odd pairs have an odd summary, compared with 2 of 28 even pairs.** That gives 38 agreements, including 26 where both counts are even. The four exceptions are UR270 p5, p35, p52 and p56.

Within each of the six rows, keep the usable positions and the number of odd summaries fixed. Reassign the odd summaries among those positions. The observed overlap is the maximum possible in each row. Only 54 of 10,160,640 combined placements do that. This comparison ignores the search for the reading and the existing dependence between copies. Most even pairs have no marks at all. The result supports a shared distinction more directly than it establishes that the distinction means half.

## A check on UR277

UR277 repeats a distinctive sequence of group sizes, **12, 8, 11, 10, 5**, at p4 and again at p56. Between them are one large pendant and five possible subtotals, p51–55. Compare those five with the five groups that follow. The only group without a broken main pendant is the third.

On p76–86 the database gives 309. The marks on p77, p78 and p81 give **306 + 3*x***. The corresponding p53 gives **307 + *x***. Equating them requires ½. P81 matters here. Its lone figure eight starts at 12 cm, at the same height as the second units knot on p77. The row's long knots give a reference of 8.75 cm.

| Possible subtotal | Following pendants | Detail at ½ | Broken main pendants |
|---|---|---:|---:|
| p51 · 280½ | 56–67 | 202½ | 4 |
| p52 · 257½ | 68–75 | 258 | 3 |
| **p53 · 307½** | **76–86** | **307½** | **0** |
| p54 · 272 | 87–96 | 40 | 9 |
| p55 · 62½ | 97–101 | 54 | 2 |

The second group already exceeds the proposed subtotal. Missing positive knots alone cannot fix it. This is one encouraging comparison on a different object, not a confirmed five-row reading.

## Reproduce

With the [pinned database](../../data/README.md) in place, run `python studies/inkawasi-halves/halves.py` from the repository root. The script opens the database read-only, prints the comparisons and regenerates [rows.csv](rows.csv). The last three columns list matching pendant numbers. Empty cells mean no match. Raw sums count only recorded knot values, including on broken cords. No estimated loss enters the 26-row search.

I checked the catalogue sums and the positions, types and values of units knots against the local January 2024 Field Guide workbooks, sheet *Cords*. The check covered UR270 p1–73 and first attachments except markers 17 and 45, UR278 p1–258, UR277 p50–101 and selected summary cords. The two compilations share source observations. The most informative physical checks would be UR278 p234 at its end, UR273B p88 at 29 cm and the widely separated knots on UR270 p67, p71 and p72s1.
