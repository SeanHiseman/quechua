# Two possible adjustment entries at Inkawasi

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Code](physical.py) · [Reproduce](#reproduce)

Two white pendant cords on UR266 each have a single light yellowish brown cord attached. **The white cords give the totals of two entries on one tied pair of khipus under the alignment below. Subtract the attached values and the results give two successive totals on a second tied pair.** The same calculation works twice, in order, with no rounding.

| UR266 pendant | First tied pair, UR274A + B | Attached value | Second tied pair, UR273A + B |
|---|---:|---:|---:|
| p109 | 607 + 1,332 = **1,939** | **112** | 502 + 1,325 = **1,827** |
| p113 | 448 + 1,402 = **1,850** | **70** | 448 + 1,332 = **1,780** |

A possible reading of p109 is **“1,939 in one reckoning, with 112 set apart, leaving 1,827 in the other.”** On p113 only the B amount changes. On p109 both parts change, by 105 and 7. This makes the attachment a candidate for a difference **between totals**, even when it cannot be identified with either component alone.

The numbers establish an arithmetic relationship. They leave open which account came first, whether anything moved, and what the unit was. Adding 112 to 1,827 describes the same relationship in reverse. These khipus were found in a storehouse assemblage associated with peanuts. The evidence cannot tell us that 112 means a tax, a loss, a count of peanuts or a particular Quechua word.

## Why line up these entries?

The [excavation study by Gary Urton and Alejandro Chu](https://www.cambridge.org/core/journals/latin-american-antiquity/article/abs/accounting-in-the-kings-storehouse-the-inkawasi-khipu-archive/417CED6AB7ED0F6D37DC7A3E84F698D5) describes the archive. The [Open Khipu Repository](https://github.com/khipulab/open-khipu-repository/tree/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970) records UR273A and B tied to each other and UR274A and B tied to each other. The two pairs came from different excavation units, UE 14 and 15, within UA 4. UR266 came from UE 12.

The [earlier computational study](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/13_sistema_incahuasi/informe.md) links the pendants of UR270 to UR274B and adds corresponding entries on UR273A and B. Its [integrated reading](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/29_lectura_incahuasi/lectura.md) leaves a disagreement around 1,939 and 1,780 unresolved. The proposal here pairs **different rows**. The 1,939 entry goes with 1,827. It is the following 1,850 entry that goes with 1,780.

For each tied khipu, read the first positive pendant in each recorded group, preserving empty groups as zero and dropping solitary marker cords. Count these entries from zero. Call the index on A *r*. Try every constant shift on B. UR273 uses the previously studied same-index comparison. To align UR274, use the separate object UR270.

For every UR270 group with nine pendants each carrying an attachment, add the nine pendants and, separately, their nine first attachments. Look for the first sum exactly on UR274B and the second within two units on UR274A. This gives a unique best shift of **B three entries ahead of A**. UR270 group numbers below include markers and start at zero. Pendant numbers throughout start at one.

| UR270 group | Pendants | First attachments | UR274B entry | UR274A entry | Attachments minus A |
|---|---:|---:|---|---|---:|
| 0 | 1,200 | 453 | 12 · 1,200 | 9 · 453 | 0 |
| 4 | 1,332 | 608 | 14 · 1,332 | 11 · 607 | 1 |
| 5 | 1,402 | 450 | 15 · 1,402 | 12 · 448 | 2 |
| 6 | 1,300 | 593 | 16 · 1,300 | 13 · 591 | 2 |
| 8 | 1,575 | 673 | 17 · 1,575 | 14 · 671 | 2 |
| 9 | 1,256 | 510 | — | — | — |
| 12 | 1,144 | 219 | — | — | — |

Every other shift scores at most one match. Remove groups 4 and 5, the two central examples, and the same shift still wins 3 to 1. Only group 0 agrees exactly on both sides. The four small discrepancies all run in the same direction. I chose the tolerance after inspecting the numbers.

Reassign the seven attachment sums to the seven pendant sums and repeat the full shift search for each arrangement. **2 of 5,040** arrangements score five. Restrict the shuffle to the five matched rows, holding groups 9 and 12 fixed, and **1 of 120** scores five. These counts measure sensitivity to row order under that shuffle. They ignore other choices made during exploration and possible dependence between the sizes of the two parts. They cannot give the probability that the proposed interpretation is correct.

## Check the other cords

Here is the whole stretch from the first through the last UR274 match. The third column uses UR273 at the same A index. No rounding or inserted rows enter the last column.

| A index | UR274 total | UR273 total | Difference | UR266 pendant with that total and attachment |
|---:|---:|---:|---:|---|
| 9 | 1,653 | 1,653 | 0 | Equal totals |
| 10 | 1,736 | 1,737 | −1 | None |
| 11 | 1,939 | 1,827 | **112** | **p109** |
| 12 | 1,850 | 1,780 | **70** | **p113** |
| 13 | 1,891 | 1,949 | −58 | None |
| 14 | 2,246 | 2,247 | −1 | None |

**The next entry is a real failure.** UR275 p94 carries 1,891 with a broken attachment reading 70. The difference needed there would be 58. Its neighbours p95–96 give 47 and 1,844, which already sum to 1,891. Applying a universal subtraction rule would spoil that balance.

Three checks put the two successes in context.

* **Search without colour or object restrictions.** Extending the same indices through the whole paired records gives 14 positions with all four inputs positive, including one equal pair. Across 7,968 positive pendant–direct attachment pairs on 366 objects, look for either total as parent and the absolute difference as child. Only UR266 p109 and p113 match. The script prints all 14 comparisons. These are rare parent values, so the count of 7,968 overstates the number of plausible competitors.
* **Start with UR266 and work back to the tied pairs.** Search every possible pair of starting indices in each tied pair, requiring two consecutive entries on each side. The sequence 1,939 then 1,850 occurs once as sums on UR274, at A11 and B14. The sequence 1,827 then 1,780 occurs once on UR273, at A11 and B11. Neither sequence occurs on the opposite pair. Adding the attachments to the white cords gives 2,051 and 1,920, which occur as consecutive sums on neither pair.
* **Check the physical form.** UR266 has three recorded plain white pendants with exactly one direct child that has no children itself. All three children are light yellowish brown (YB), with knotted ends. The third example, p86, gives 2,114 − 94 = 2,020, the amount on UR275 p66. The earlier [Inkawasi analysis](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/13_sistema_incahuasi/informe.md) already noted this difference. The two tied pairs do **not** reproduce both sides at p86 under the present rule. Colour and branching cannot be separated as explanations in this sample.

UR269 p64–66 give 1,827, 1,780 and 47 together. Both larger cords are marked broken. The next block begins with another 1,780 at p80. UR275 p88 reads **1,825**, two short of 47 + 1,780 on p89–90. Its p91 reads 1,780. [Urton’s chapter 9, tables 9.2–9.3](https://www.academia.edu/55511858/Urton_La_Historia_Inka_en_Nudos) already documents the UR275 discrepancy and the relationship between UR266 and UR275. The repeated difference of 47 could link a balance to the next entry. This makes the two matches dependent evidence.

### What to examine on the objects

On UR266 the relevant attachments have OKR cord IDs 3053830 (p109, recorded knot groups worth 100 + 10 + 2) and 3053831 (p113, one group worth 70). Both parents and both attachments have knotted ends.

The two principal rows use UR274A p39, p42 and UR274B p62, p66, against UR273A p37, p40 and UR273B p69, p73. **UR274B p62 is broken** and both UR274B p66 and UR273A p37 are ravelled. The recorded p62 has contributions in all four decimal places. No values have been restored. If broken input cords are excluded, only the second of the two exact comparisons survives. Requiring every component to end in a knot excludes both.

A fresh reading should verify the parents of the 112 and 70 cords, then independently record those eight component cords without the expected totals. Particularly useful checks are the repeated internal differences on UR274A (607 − 563 and 448 − 404 both give 44) and UR274B (1,332 − 1,315 and 1,402 − 1,385 both give 17). The next A cords each read 30. The corresponding B cords read 10 and 17. The catalogue leaves these discrepancies unresolved.

## Did the named Chucuito accounts survive on cords?

The [Chucuito study](chucuito.md) identified 28 accounts with two opening amounts and a series of named deductions. The Inkawasi comparison is a separate test of how amounts can be related across records. **No Chucuito name or livestock label has been transferred to Inkawasi.**

Ignoring order and group boundaries yields 30 object–account combinations across the 689-object master CSV, covering just six distinct accounts. For a stricter check, I rebuilt families from OKR parent IDs. In the master CSV, 219 UR270 rows list p158 as parent. OKR has at most four direct attachments on any UR270 cord.

The search visits each pendant, then its descendants in ordinal order, then the next pendant. It uses 53,221 cords in 6,549 groups linked to actual cluster records on 603 objects. It tests consecutive values in both directions, including zeros and broken readings. The results agree for the original and proposed account boundaries.

| Within one recorded group | Contains all required amounts, with multiplicity | Consecutive in either direction |
|---|---:|---:|
| Both opening amounts | 41 | 5 |
| All named deductions | 15 | 0 |
| Complete account | 1 | 0 |

The single unordered complete case is Yunguyo at Spanish sentence 107 on AS014 (KH0015). Its catalogue notes explicitly withhold numerical readings because of irregular knot placement. It cannot support an identification. The negative result leaves other layouts, missing cords and unrecorded objects open.

## Reproduce

Save [physical.py](physical.py) and the pinned [OKR 2.1.0 khipu.db](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db) together. Run `python physical.py` with Python 3.11 or later. For the Chucuito comparison also save [chucuito.py](chucuito.py) and its [two inputs](chucuito.md#reproduce), then run `python physical.py --chucuito`. The scripts use the standard library. Input checksums are in the [repository instructions](README.md#reproduce) and the Chucuito note.

The comparison uses catalogue readings, including damaged ends, and sums the recorded knot values separately on each cord. The study is exploratory. I saw the examples before designing the checks. The alignment and proposed function need replication on independently read objects. I have not established priority.
