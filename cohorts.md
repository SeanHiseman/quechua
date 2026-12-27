# What can the Santa accounts be counting?

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Code](cohorts.py) · [Reproduce](#reproduce)

**The sixth position in a Santa row often supplies the fifth in the next. It is usually too small to supply both the third and the fifth.** This distinction lets us test a concrete livestock reading and look for a documentary counterpart to one passage.

A second result helps locate passages worth reading. Hide the physical ordering of 64 nonempty rows on four khipus. Two arithmetic rules pick out 17 possible links among 4,032 directed pairs. **Sixteen links point to the actual next row.** Adding a third rule leaves eight, all correct. The rules recover only eight of 58 real steps at this stricter setting. Most of the evidence comes from two objects.

## A reading of six rows

On [UR089, Museo Temple Radicati no. 5](https://www.khipufieldguide.com/catalog/KH0325.html), start at pendant 153. In the language of accounts, I would read the passage this way.

> One balance starts at 4 and ends at 15. There are 19 additions and 8 deductions. The other starts at 45 and ends at 60, with 28 additions and 13 deductions. Of 27 units recorded for the following entries, 23 appear there and 4 are accounted for on attached cords.

These are amounts summed over five steps. No duration or unit is known. The 23 includes the last row's 5, while the 28 includes the first row's 10 instead. The two figures differ because the amounts move one row before entering the balance.

| Pendants | 1 | First balance (2) | Add (3) | Second balance (4) | Add (5) | For next row (6) | Attached to 2 | To 4 | To 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 153–158 | 4 | 4 | 3 | 45 | 10 | 5 | 4 | 4 | 0 |
| 159–164 | 4 | 3 | 1 | 52 | 5 | **4** | 4 | 3 | 0 |
| 165–170 | 4* | 1 | 5 | 53 | **3** | 5 | 3 | 4 | **1** |
| 171–176 | 0* | 5 | 5 | 54 | 5 | 5 | 1 | 2 | 0 |
| 177–182 | 4 | 10 | 5 | 58 | 5 | **8** | 0 | 1 | 0 |
| 183–188 | 4 | 15 | 6 | 60 | **5** | 2 | 0 | 3 | **3** |

The asterisks mark broken first pendants, which do not enter the equations. The subsidiary carrying the 1 on p169 is also marked broken. I use its recorded figure-eight knot. The table omits attachments outside the three tested positions.

The most informative step is p159 → p165. For each balance, **add its own input and subtract the next row's attached amount**, giving 3 + 1 − 3 = 1 and 52 + 5 − 4 = 53. The 4 on p164 splits into 3 on p169 and 1 on its subsidiary. Even with p169 hidden, the following balance gives a second way to read it, namely 54 + 2 − 53 = **3**. All four units are spoken for. The 5 on p167 must come from elsewhere if these are nonoverlapping counts.

## Recovering order with the numbers alone

Write c2 for position 2, s2 for the sum of its direct subsidiaries, and a prime for the proposed successor. For every ordered pair of distinct rows, require both

- c4 + c5 = c4′ + s4′
- c6 = c5′ + s5′

Then ask whether **c2 + c3 = c2′ + s2′** also holds. No row numbers, first positions, colour or object labels enter the comparisons once the rows have been formed. Check the suggested links against the catalogue afterwards.

| Source of pairs | Pairs tested | Actual steps | Two rules hit | Of which actual | All three hit | Of which actual |
|---|---:|---:|---:|---:|---:|---:|
| UR088 | 56 | 7 | 0 | 0 | 0 | 0 |
| UR089 | 870 | 27 | 11 | 11 | 6 | 6 |
| UR090 | 272 | 16 | 5 | 5 | 2 | 2 |
| UR091 | 72 | 8 | 1 | 0 | 0 | 0 |
| Different objects | 2,762 | 0 | 0 | 0 | 0 | 0 |

The false link is UR091 p13 → p31. All six strict links on UR089 are p80 → p86 and **p153 → p159 → p165 → p171 → p177 → p183**. The next step fails both balance equations. Using the alternative Radicati readings throughout UR089 gives 17 true links among 20 under the two rules and 8 of 8 under all three. These are different records of the same object. Different objects also span different ranges of amounts, making some false matches unlikely.

**P186 deserves inspection.** The master lists one single knot with value 60. Bonilla's comparison gives 10 in the Harvard column, while his transcription of Radicati's [FTR-019](https://khipus.up.edu.pe/archivo-radicati/ftr-019/), p. 12, col. 184, records six singles. The preceding row predicts 58 + 5 − 3 = 60. Reading 10 removes the last link and leaves four exact steps in the passage.

## Which interpretations survive?

### One group of young animals divided in two

[Andean alpaca classifications](https://whyalpaca.com/wp-content/uploads/2023/07/situacion_actual8.pdf#page=23) can group both sexes together at birth and distinguish later age classes. Suppose c6 counts **all** young in one period and c3′ and c5′ count two disjoint groups coming solely from them one period later. Even with losses, **c3′ + c5′ must be at most c6**. This test gives the hypothesis every unit in c6, ignoring any deductions.

| Khipu | Steps violating this limit | Steps where c5′ alone fits | Minimum demand in any order | Maximum supply in any order |
|---|---:|---:|---:|---:|
| UR088 | 7/7 | 7/7 | 150 | 107 |
| UR089 | 23/27 | 27/27 | 171 | 129 |
| UR090 | 14/16 | 15/16 | 289 | 229 |
| UR091 | 7/8 | 6/8 | 85 | 57 |

That is **51 failures in 58 steps**. Keeping only positive triples with no break flagged on those three pendants leaves 43 failures in 45. The fifth position alone fits under the ceiling in 55/58, equals the sixth in 36/58 and equals it after adding s5′ in 37/58. On UR089 the latter count is 24/27, on UR088 only 1/7.

Could we be reading backwards or grouping the wrong neighbours? Allow any ordering within an object, preserving the number of uninterrupted sequences (three on UR089, one elsewhere). Each sequence has a first row whose demand can be ignored and a last row whose supply cannot be used. Drop the largest demands and smallest supplies, even if the two choices conflict. **Even these generous bounds leave a shortfall on every object.** More restarts, missing rows, new arrivals, overlapping classes or different units could change the conclusion.

Bonilla also considers a different model in which c3 and c6 count male and female births in the **same** row. Among 52 positive pairs without break flags, c3 is smaller 39 times, larger four times and equal nine times. The totals are 272 and 430. For comparison, [Quispe-Miranda and colleagues](https://repositorio.inia.gob.pe/server/api/core/bitstreams/b06aab1a-f0e1-49bb-a2c6-4d8f82f7d20d/content#page=2) report 1,972 males and 1,989 females at birth in a modern Peruvian alpaca herd. Selective retention could explain an imbalance. The rows may recount animals, and the modern herd is only an analogy. Livestock remains possible.

### People grouped by tribute payment

[Medrano and Urton, pp. 13–15](https://www.academia.edu/37972713/Toward_the_Decipherment_of_a_Set_of_Mid_Colonial_Khipus_from_the_Santa_Valley_Coastal_Peru) consider grouping people with similar first-cord payments. [The Museo de Arte de Lima](https://artsandculture.google.com/story/TwURueXdUOqKzA) reports dates for two Santa samples earlier than the 1670 census. A direct match to its names remains uncertain.

Can grouping by the first number explain the match between additions and changing balances? Within each uninterrupted run of equal positive c1, hold the balances and subsidiaries fixed. Shift the pairs (c3, c5) together around a circle over the source rows of the steps in that run. This preserves the amounts, their pairing and their cyclic order. Score one for each positive input exactly matching its own change plus deduction. Leave c6 out entirely.

In 44 steps there are **29 matches out of 88**, against a mean of 11.59 over all rotations. Only 24 of 691,200 joint shifts do as well or better. This tests a particular assumption that the starting position of each sequence of inputs is arbitrary. Shared trends, other sorting rules or linked payment obligations could also create alignment. This exploratory comparison cannot assign a probability to the tribute hypothesis. Even a linked account need not represent years.

## Recovering broken cords

On UR089 I asked what each balance would require for every broken, zero-valued c3 or direct subsidiary on c2 or c4 belonging to an eligible step. Hold all other entries fixed. Each prediction uses the original CSV alone.

| Cord | Required value | Evidence from Bonilla's transcription of Radicati |
|---|---:|---|
| p50s2 | 10 | No value recorded |
| p117s1 | 7 | No value recorded |
| p119s1 | **2** | 2 on col. 118, p. 8. Proyecto Khipus instead gives 5 |
| p148s2 | 2 | Only a short remnant |
| p149 | 4 | Broken before the level of neighbouring unit knots |
| p156s2 | **1** | Figure-eight on col. 154, p. 10. Proyecto Khipus gives 4 for the two subsidiaries together, against Radicati's 5 |

The two correspondences were already noted in Bonilla's work. I used his transcription and comparison table, without direct access to the original manuscript. All four unsupported values remain conjectural.

As a check, hide each positive term in those roles on UR089 with no break flagged on the term itself. The equations recover **9/24** c3 values, **4/13** individual s2 contributions and **9/15** individual s4 contributions. Outside the five steps in the table these fall to **4/19, 0/9 and 5/11**. Inferring p148s2 = 2 and p149 = 4 would extend the passage back to p141 with Radicati's extra 1 at p156. That attractive extension depends on the two least reliable kinds of prediction. I have left it out of the counts.

## What would identify the subject?

A useful paper parallel would give two named quantities changing in tandem. For UR089 look for **4, 3, 1, 5, 10, 15** beside **45, 52, 53, 54, 58, 60**. Then check the two deductions of **1 and 3 from 4 and 8** without using them to choose the match. A single shared grand total would be much weaker. The present evidence identifies numerical roles. The units, people, time intervals and any spoken wording remain unknown.

## Reproduce

Run `python cohorts.py` with [cohorts.py](cohorts.py) and the [pinned master CSV](https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv) in one directory. Python 3.11 or later, standard library only. [Input checksums](README.md#reproduce).

- Use the four Santa objects studied with consecutive six-pendant rows in Bonilla P22. Take primary pendants in numeric order. Omit markers p73 and p140 on UR089 and p31, p38 and p57–60 on UR090, following the [colour grouping](santa.md). All-zero rows interrupt the sequence. A break flag means termination B or a note containing “broken”, including “almost broken”.
- The main tables use unchanged CSV numbers. The [UR090 decimal proposal](santa.md) plus reversing the uncertain p40–41 on UR091 gives 17 real neighbours among 18 two-rule matches and 9/9 with all three. Omitting p63–66 in place of p57–60 with original values gives 15/16 and 8/8. The script also runs the p186 alternative and the full UR089 comparison using differences from Bonilla's `p231_consenso.csv` Radicati column, including p132 = 10.
- David Bonilla, *La cuenta de la cuarta cuerda y las secundarias como salidas en khipus de Santa y Paracas*, v1.1, 24 November 2026 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)), supplies the equations, the five-step second balance, alternatives for s5, the livestock proposals and the archival comparisons. See `CUENTAS.md`, P7, P22, P32–33, P102–103, `RADICATI_UR089.md` and `radicati_ur089_transcripcion.md`.
- The contributions here are the pooled search for neighbours, the supply bounds, the within-run rotation test and the recovery checks by cord role. The objects and equations were chosen with prior knowledge of the patterns. These are retrospective tests. Priority for the tests has not been established.
