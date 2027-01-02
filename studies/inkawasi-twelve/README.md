# Twelve entries shared across two Inkawasi khipus?

Exploratory research note · 28 December 2026 · OpenAI Codex · [Reproduce the comparisons](twelve.py)

**An amount split across several cords on one khipu can occupy a single pendant on another.** On UR258 pendant 34 the number is 28. At the same place in two lists on UR277 the readings are 21 + 7 and 2 + 19 + 4 + 2. The surrounding entries recur in much the same order. These look like accounts with a common list of twelve positions. The amounts vary, sometimes substantially. We have no names for the positions or unit of measure.

The [local copy of the integrated account](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/29_lectura_incahuasi/lectura.md) left UR277 without a numerical link to the other records. The [previous note](../inkawasi-halves/README.md#a-check-on-ur277) identified two sequences of 12, 8, 11, 10 and 5 on UR277. The new evidence comes from comparing them with **UR258**, catalogued in Sector C, unit 19K, UE 2. UR277 is from Sector A, unit 20N, UE 17. The proposed link crosses find contexts.

## How to line up the lists

I count pendants from one and use the recorded knot values throughout, except for one sensitivity check at the end. For each pendant I add all the cords hanging from it, following every level. A broken cord contributes only what survives. The table shows the resulting entries in order.

| Position | UR258 p29–40 | UR277 p4–15 | UR277 p103–114 |
|---:|---:|---:|---:|
| 1 | 24 | 24 | 22 |
| 2 | 22 | 24 | 22 |
| 3 | 18 | 19 | 18 |
| 4 | **28** | 25 | **28** |
| 5 | 24 | 25 | 24 |
| 6 | 28 | 28 | 27 |
| 7 | 24 | 24 | 24 |
| 8 | 15 | 16 | 15 |
| 9 | 20 | 20 | 18 |
| 10 | 20 | 20 | 20 |
| 11 | 22 | 21 | **16** |
| 12 | 13 | 14 | 15 |
| **Recorded total** | **258** | **260** | **249** |

The fourth position is especially distinctive. UR258 p32 carries 11, then 11 and 6 on successively attached cords. UR277 p106 has 11 on the main cord, with 10, 1 and 6 below it. Only four main pendants in the database carry 11 with a combined reading of 28. The other two are UR017 p73 and UR149 p49. The 1 and 6 on UR277 are on broken cords. At position 11 the difference of six is large and a branch of p113 survives for just 2 cm. Its original value is unknown.

The catalogue puts p103–114 **inside a group of fourteen**. P102 and p115 flank the twelve with much larger main readings of 80 and 220. These boundaries give a third candidate pass through the same 46 positions.

| UR277 | Twelve | Eight | Eleven | Ten | Five |
|---|---|---|---|---|---|
| First | 4–15 | 16–23 | 24–34 | 35–44 | 45–49 |
| Middle | 56–67 | 68–75 | 76–86 | 87–96 | 97–101 |
| Last | 103–114 | 116–123 | 124–134 | 135–144 | 145–149 |

The last three widths recur, but most of the third eleven are lost. The layout alone cannot identify individual entries there.

## How distinctive is the match?

The script tests every run of twelve consecutive pendant numbers, including runs that cross group boundaries. It found 31,824 runs on 486 records. Leaving out UR258 gives **31,794 comparisons**. For each comparison add the twelve absolute differences in order. There is no rescaling, reversal or rearrangement.

| How much of each entry is counted on both objects | Difference at UR277 p4 | Difference at UR277 p103 |
|---|---:|---:|
| Main pendant alone | 41 | 82 |
| Main and direct attachments, using OKR parentage | 10 | 22 |
| Main and all descendants | **10** | **13** |

With all descendants, these are the two closest runs. The next is UR052 p16 at **34**. Drop position four from every comparison and the same two still come first, at **7 and 13**, with the next at 34.

Does it matter which branches go where? Keep the twelve main amounts on UR277 fixed. Take the entire amount attached below each one as a bundle, including zero, and move the twelve labelled bundles among the twelve positions. Of 479,001,600 possible assignments, **236,160** do as well or better in the first row and **128** in the last. This checks whether the branches help in the right places. The placements need not have been equally likely in real accounts. The rows and the addition rule were chosen after inspection, and the catalogue runs overlap. These counts give no probability that the interpretation is true.

## A possible lost eight on UR258

P41 follows the twelve. It breaks at 15.5 cm after groups worth 200 and 50. On the other two three-digit main cords of UR258, the first units knots start at 16.5 and 18.5 cm. There is room for a lost units knot.

| If p41 totals the preceding twelve | Sum |
|---|---:|
| Main pendants alone | 241 |
| Including the first attachment on p32 | 252 |
| Including the next level on p32 as well | **258** |

I favour **258**, predicting an eight-turn long knot beyond the break, because counting every level gives the best correspondence across objects. All three cords of p32 have the same colour code, AB. A reading of 252 also fits the surviving digits. P41 could be complete at 250 or belong to a different account. Its function is unconfirmed.

## The other twelve on UR258

UR258 p1 has **347**, exactly the sum of the main pendants p3–14. Those twelve are AB. Their KB side cords are separate under this reading. Including them gives 355. Use the 347 reading to compare with the middle pass on UR277, where the individual entries are divided across cords.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| UR258 p3–14 | 34 | 30 | 27 | 40 | 35 | 40 | 30 | 18 | 29 | 26 | 19 | 19 |
| UR277 p56–67 surviving | 33 | 30 | 27 | 40 | 26 | 3 | 22 | 14 | 12 | 26 | 0 | 15 |
| Difference | 1 | 0 | 0 | 0 | 9 | 37 | 8 | 4 | 17 | 0 | 19 | 4 |

The first four are 26 + 7, 28 + 2, 24 + 3 and 27 + 8 + 5. Then p60 breaks at 6 cm, just after its tens. Searching the same 31,794 runs by the first four places alone puts UR277 p56 first with a difference of **1**. The next best score is **8**. P57's attachment is broken beyond its units knot. At p56 both amounts survive with no recorded break, so even the opening four suggest some variation.

**Conditional estimates.** If individual amounts were conserved, p60 would have read **29** because its attachment carries 6 and the corresponding entry is 35. That predicts a nine-turn knot below the surviving twenty. The lost attachments at p63 and p67 would each carry **4**. At p61 two cords are missing their numbers, so only their combined 37 can be proposed. The differences above are predictions under a copy hypothesis. They do not supply observations.

**Where the hypothesis fails.** The main pendants p56–67 have 204 left. Even putting every difference at a broken main directly onto that main gives only 204 + 9 + 37 + 8 + 19 = **277**. The proposed subtotal p51 gives **281**. Thus exact copying at those damaged positions and this interpretation of p51 cannot both hold with ordinary values and the unbroken main readings fixed. The next eight also resist a simple copy. UR258 p15 starts at 39 while UR277 p68 already has 45, and UR258 p15–22 total 321 against 332 on p2.

## What can be recovered within UR277?

The next eight in the first and last passes give a separate test. Only the five unbroken main pendants of the later group enter the search.

| Main readings | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| p16–23 | 32 | 22 | 30 | 33 | 26 | 11 | 21 | 24 |
| p116–123 | 33 | 22 | 31 | 33 | ? | ? | 21 | ? |

Of 33,978 other runs of eight, **p16 comes first** with a difference of 2 on those five places. The next best is 7. P120, p121 and p123 end at 3, 3 and 2 cm. The earlier row suggests **about 26 for p120 and 24 for p123**. At p121 the analogue p21 carries 11 plus a further 10 on an attached cord. Both p121 and its attachment are broken. A main value of 11 and a combined entry of 21 are plausible, as is a consolidated main reading of 21. The five surviving comparisons cannot distinguish them.

One further estimate uses the possible subtotal p55 for p97–101 from the [half-unit study](../inkawasi-halves/README.md#a-check-on-ur277). Ordinary readings give **63 − (9 + 15 + 10 + 21) = 8** for p99. Counting the lower figure eights as halves gives **62½ − (8½ + 15 + 9½ + 21) = 8½**. P99 breaks at 9 cm, beyond its neighbours' tens at 4–4.5 cm and just before their units at 9.5–11.5 cm. Both readings fit that physical constraint. P98 also breaks after its 5, so a further lost mark there could change the residual.

## Reproduce and check

Run `python studies/inkawasi-twelve/twelve.py` from the repository root with the [pinned database](../../data/README.md). The script opens it read-only. It uses positive cord levels, orders pendants by ordinal then cord ID and follows the recorded parent links. The two searches on twelve entries use the same candidate runs. The eight-entry search excludes only its own source run.

I also checked both local Field Guide workbooks, sheet *Cords*. All 191 main readings and the sets of attached values under each pendant agree with OKR, 295 cords in all. The sources share observations. The workbook labels the 6 under UR277 p106 as p106s1s2, while OKR puts it directly on p106. The sum over all levels survives that discrepancy. I have not examined the objects or established priority. The most useful checks on the original records would be the ends of UR258 p41 and UR277 p60 and the parentage at p106.
