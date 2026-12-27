# Two possible hundreds on the Nazca khipu UR113

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Code](nazca.py) · [Reproduce](#reproduce)

**Try reading two neighbouring pendants as 104 and 103.** The Open Khipu Repository (OKR) gives 14 and 13. Both have a single upper knot, a lower long knot and five attached cords. The positions of the upper knots suggest an empty tens place. The amounts on the attached cords give a second way to read the parents.

| Pendant | OKR | First four attachments | Last attachment | Sum |
|---|---:|---|---:|---:|
| p150 | 14 | 10 + 20 + 30 + 4 | 40 | **104** |
| p151 | 13 | 10 + 30 + 3 + 20 | 40 | **103** |

Both use 10, 20, 30 and 40 once each. Those four amounts make 100. The small amount moves from fourth to third position and changes from 4 to 3. The long knot on the parent changes by exactly that amount. All twelve cords have knotted ends in OKR.

The tentative reading is **two totals with the same four large parts and a different small part**. The two rows may reuse a template. We cannot tell what the parts counted, whether one entry followed the other in time or what a reader would have called them.

## Where is the tens place?

[Single overhand knots](https://www.khipufieldguide.com/guidebook/KhipuSigns.html) can record different powers of ten. Their [distance from the main cord](https://www.khipufieldguide.com/guidebook/Introduction.html) helps a reader locate each decimal place. Here, the relevant comparison comes from other cords on the same object.

![Knot cluster starts on p150–156. The upper clusters of p150 and p151 are at 5, above the tens on p152–155 and level with the first cluster of p156.](nazca.svg)

I excluded the whole p150–161 group and used the 11 other pendants with three clusters contributing hundreds, tens and units in that order. Their recorded ranges in centimetres are **3–5**, **6.5–9.5** and **13.5–17**. Nine reference pendants belong to one group and two to another. A local check is p156, whose three clusters start at 5, 8 and 15.5.

The upper clusters on p150 and p151 both start at **5**. The lower ones start at **14 and 15**. Reading the first cluster as 100 keeps all knots in place. The recorded 14 and 13 require the tens to sit higher than any in the reference sample. Knot spacing varies, so position alone cannot settle the question.

### Where the proposed reading fails

I checked every UR113 pendant with exactly two clusters, a group of single knots valued at ten each followed by one long or figure-eight units knot. Of 70 such pendants, four begin in the observed hundreds range.

| Pendant | OKR | Higher reading | Direct attachments sum to |
|---|---:|---:|---:|
| p52 | 17 | 107 | 131 |
| p150 | 14 | **104** | **104** |
| p151 | 13 | **103** | **103** |
| p158 | 14 | 104 | 192 |

The last case is a useful warning. Even within the same group, almost the same knot positions can accompany a different kind of entry. I would leave p52 and p158 open.

Across OKR, 415 pendants have the same two-cluster format and at least two positive direct attachments. Thirteen balance at their recorded values. Four balance when the leading group is read one place higher. The two other candidates have weaker positional evidence.

* **UR022 p216** would change from 19 to 109. Its first cluster at 24.5 lines up with tens on p215 and p217 at 24.5 and 25.
* **UR253 p18** would change from 14 to 104. Its upper cluster at 6.5 lines up with tens on p13. Several children are broken. Use cord ID 3051951 because two pendants share ordinal 18.

## Can a reader recognise a breakdown before seeing the last amount?

The [previous UR113 study](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/k_UR113/informe.md) reports 17 exact totals in 95 families and a tendency for dark brown to come last. [Earlier work on depth](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/t_subsidiarias_profundas/informe.md) also identifies this object. Here I test whether colour and depth help decide **which rows to add**. The [Inkawasi study](physical.md) motivated the comparison. The dark-brown rule emerged on UR113 itself.

A family consists of a pendant and the cords directly attached to it, in recorded order. A dark ending means the last of those cords is plain dark brown (KB) or a mixture or sequence of dark brown and white (KB:W, W:KB, KB-W or W-KB). Other combinations are outside the rule.

**Keep 14 and 13 unchanged for this entire test.** Start with positive pendants with at least two direct attachments. Hide the last amount. Exclude cases where the parent or any direct child is marked broken. Require the visible children to sum to a positive value below the parent, leaving something for the last child. This removes p150 and p151 because their visible sums already exceed the catalogue readings. Separate families with and without further branches.

| Comparison | Exact sums with a dark ending | Exact sums with other endings |
|---|---:|---:|
| UR113 before those exclusions | 15/50 | 2/45 |
| UR113 with no further branches | **12/17** | **0/24** |
| UR113 with further branches | 0/5 | 1/5 |
| UR169 with no further branches | 2/8 | 0/1 |
| All remaining objects with no further branches | 0/40 | 27/539 |

The rule suggests reading the last dark cord as the remainder of a total on some shallow rows of UR113. For example, p229 gives 60 with 13 on the first attachment. It predicts 47 on the last one. Next, p230 gives 70 with 13 and 2, predicting 55. Both are exact. The five failures are p153, p191, p204, p233 and p236. On p153 the recorded last value is 10 where the calculation needs 20. The rule fails to generalise across the other objects.

Applying this interpretation to p150 and p151 gives a useful cross-check. With the upper knots read as hundreds, the visible sums of 64 and 63 predict **40 on both dark final cords**. The two dark cords (OKR 3024510 and 3024515) each have four single knots, starting at 7 and 8 cm respectively. OKR gives each a value of 40. This restates the arithmetic in the first table. It is not a new independent observation.

### How much does colour add?

Withhold one recorded group at a time. On the other groups, ask whether a majority of similar rows balance, counting ties and empty sets as no. Predict whether the last value will equal the parent minus the visible sum. Each of the 41 shallow UR113 rows is tested once.

| Definition of similar | Correct decisions | Exact sums found out of 12 |
|---|---:|---:|
| All training rows | 29/41 | 0 |
| Same number of attachments | 25/41 | 0 |
| Same answer to “would the missing amount be at least as large as every visible one?” | 29/41 | 0 |
| Nearest by parent value, visible sum and count | 24/41 | 1 |
| Same dark-ending status | **36/41** | **12** |

The nearest comparison sums absolute rank differences across the three visible features and includes ties. Ranks use all 41 rows without their hidden last amounts.

For a second comparison, shuffle the dark labels only among last cords within each group. The fraction of arrangements keeping all 12 successes dark is 1/12,320. Also require the same number of children and only four successes have any colour comparison left. The fraction rises to **1/16**. Matching the exact parent amount, visible sum and child count leaves no informative comparisons. Colour helps the tested predictions, but we cannot isolate it from all the other features.

I chose the object, colour family and filters after inspecting the data. The group tests reuse those choices. These are exploratory checks, with no correction for the wider search. The pattern could mark a recurring category that happens to complete a sum. A general sign for addition, a name for the category and a spoken-language reading all remain unestablished.

## What would settle the reading?

An independent examiner could record the intervals on p150–156 without seeing the totals, then check the attachment order and the four single knots on the two final brown cords. Evidence that p150 and p151 share a tens band with p152–155 would weaken the proposed hundreds. So would a change in which children belong to these two parents.

For object identification use **UR113 / KH0349**, 332 pendants, OKR cord IDs **3024008** and **3024009**. The [Field Guide catalogue](https://www.khipufieldguide.com/catalog/KH0349.html) gives museum number 1924.18.0001. OKR and the [illustrated catalogue, pp. 402–403](https://www.ccincagarcilaso.gob.pe/wp-content/uploads/2023/01/ey-libro-quipus-y-quipucamayoc-codificacion-administracion-antiguo-peru-v2.pdf#page=204) associate UR113 with 1931.37.0001. I used the shared khipu identifier for analysis. I have not examined the original or established priority.

## Reproduce

Place [nazca.py](nazca.py) and [OKR 2.1.0 khipu.db](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db) together and run `python nazca.py` with Python 3.11 or later. The script uses the standard library and opens the database read-only. It prints the individual predictions, controls, knot positions and four alternative readings. The [diagram](nazca.svg) plots cluster starts, with one dot per cluster regardless of knot count. The data checksum is in the [repository instructions](README.md#reproduce).
