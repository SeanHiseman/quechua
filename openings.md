# Can cord colours distinguish two balances?

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Code](openings.py) · [Reproduce](#reproduce)

**The first small cords attached to two different positions give a consistent cue to which account is which.** In ten sequences on five Santa Valley khipus, the first recorded attachments to position 2 are each a single colour. The first attachments to position 4 always include a multicoloured cord. In the clearest passage, the two accounts also differ in how much of their opening stock could still be present at the end.

This gives a possible way to recognise the roles of two fields even before assigning numbers to knots. It needs a check on previously unexamined material. One of two comparison khipus from Paracas gives the opposite reading.

## How to read the cue

Use the same six positions as in [the previous study](cohorts.md). Positions 2 and 4 are proposed balances. Position 3 adds to 2. Position 5 adds to 4 and often receives an amount from the preceding row's position 6.

Within each sequence, scan forward separately on positions 2 and 4. Stop at the **first pendant in each position that has direct subsidiaries**, including those without recorded knots. These two pendants can fall in different rows. Call a set plain if each subsidiary has one colour code, even if the cords differ from each other. Call it mixed if at least one cord combines or changes colours. The comparison uses neither totals nor knot types.

| Khipu | Sequence begins | First subsidiaries on position 2 | First subsidiaries on position 4 |
|---|---:|---|---|
| UR087 | p1 | p29 · LG | p4 · AB:MB and AB |
| UR087 | p8 | p35 · LG | p65 · W:KB |
| UR087 | p15 | p42 · LG | p72 · W:KB |
| UR087 | p22 | p49 · LG | p51 · AB:KB |
| UR088 | p1 | p2 · GG and MB | p4 · MB-KG |
| UR089 | p1 | p2 · AB | p4 · W:KB |
| UR089 | p74 | p75 · BG | p83 · W:HB |
| UR089 | p141 | p142 · GG | p144 · W:AB |
| UR090 | p1 | p14 · YB | p48 · W:AB:LA |
| UR091 | p1 | p2 · LG | p4 · MB-YG |

The p numbers identify the parent pendants. A colon or hyphen in the colour code indicates more than one component. For example, on [UR089](https://www.khipufieldguide.com/catalog/KH0325.html) the third section begins with a greyish green subsidiary on p142 and a white and light brown one on p144. Two rows later, p154 has a medium grey subsidiary worth 4 and p156 has a white and medium grey subsidiary also worth 4. The latter has a second, broken subsidiary. The contrasting treatment of two recorded 4s makes quantity alone an incomplete explanation.

### How distinctive is it?

- **First versus last.** The contrast appears in 10/10 sequences looking forward and 3/10 looking back from the end. In UR090 the contrast holds at every possible starting point, so it gives no direction there. Moving the late UR090 cut to p57 leaves the opening result unchanged.
- **Across all 112 rows.** Position 2 is plain in 23 of its 50 occupied rows, position 4 in 6 of 55. In the 33 rows where both have attachments, 10 have plain on 2 and mixed on 4, zero have the reverse, 19 have both mixed and four both plain. Excluding subsidiaries with a recorded zero gives the same 10/10 openings and 10 versus zero contrasting rows. One row drops out of the contrast and another enters.
- **Elsewhere.** On UR118 the opening contrast holds. On UR119 it reverses. In the 28 Paracas rows with usable attachments in both fields, the two directions occur seven and five times. This is weak evidence for a general convention. UR092 has only one direct subsidiary in the master, on p2, so it cannot supply a paired check.

As a separate check, I repeated the Santa comparison with the [Open Khipu Repository 2.1.0 database](README.md#reproduce). Joining level-two cords to their parents by `pendant_from` and reading `ascher_cord_color.full_color` gives the same 20 first parent numbers and the same 33 paired classifications. The catalogues share observations. They also differ in details, including an extra subsidiary at UR087 p304 in OKR.

### What if the starts were arbitrary?

Move the starting point around each sequence, wrapping at the end. Move both fields together, retaining all gaps, local colour runs and same-row associations. For [UR087](https://www.khipufieldguide.com/catalog/KH0323.html), move the four interleaved sequences in step. With separate offsets for UR089's three sections the fraction reproducing the contrast everywhere is

`(4/12) × (1/8) × (2/10) × (3/10) × (2/10) × (17/17) × (3/9) = 1/6000`.

Requiring one common offset for the three UR089 sections gives **1/720**. With zero-valued subsidiaries excluded, the two fractions become 3/3200 and 1/576.

These fractions describe the chosen comparison. I noticed the pattern while inspecting the data, including a group of apparent tens whose readings disagree across catalogues. The ten sequences share five objects, the starts were previously reconstructed, and many other colour questions could have been asked. Neither fraction measures the probability of a deliberate sign. Changes of yarn supply or workshop practice could produce a positional pattern.

## What might the two accounts mean?

On UR089, a run of three deductions exactly offsets the opening amount in position 2. The next balance therefore equals the new input. Then the deductions stop.

| Starting pendants | First account | Second account |
|---|---|---|
| 153 → 159 | **4** + 3 − **4** = 3 | 45 + 10 − 3 = 52 |
| 159 → 165 | **3** + 1 − **3** = 1 | 52 + 5 − 4 = 53 |
| 165 → 171 | **1** + 5 − **1** = 5 | 53 + 3 − 2 = 54 |
| 171 → 177 | 5 + 5 = 10 | 54 + 5 − 1 = 58 |
| 177 → 183 | 10 + 5 = 15 | 58 + 5 − 3 = 60 |

The first three deductions are on white and medium grey subsidiaries. On p160 two 2s make 4, followed by 3 on p166 and 1 on p172. This gives a possible reading of the operation as **replace, replace, replace, then accumulate**. The amount is replaced in the arithmetic. The individual units removed need not be the old ones.

I checked for the same coincidence outside this passage. Require positive opening balance, input and closing balance. The two equalities hold in 4/81 eligible Santa steps for position 2, including one on UR091 (3 + 2 − 3 = 2). They hold in 0/96 for position 4. Neither position has an example in the two Paracas comparisons. This is a description of one unusual passage. A rule for all rows would fail.

### How many of the original units could remain?

Suppose these are consecutive inventories. Each addition brings in new units, the deductions remove units, and removed units never return. Allow a deduction to take old or newly added units in any combination.

- **First account.** Only one unit was present at p165. At most one of the original four can survive to p183. At least **14 of the final 15** entered during the passage.
- **Second account.** Only 13 units left over the five steps. At least **32 of the original 45** must remain among the final 60. Even stopping before the disputed 60, at least 35 originals must remain among 58.

Thus a literal stock reading requires rapid replacement in the first category and substantial retention in the second. A paper inventory distinguishing longstanding stock from incoming batches is worth testing. A population with selective removals, two monetary balances or transfers through linked administrative units could also give this arithmetic. Money or returning individuals would undermine the identity bounds. The data do not establish the subject, the interval between rows or a Quechua reading.

## A test on new evidence

On a new Santa-like record with an independently identified start, identify the two balance fields but conceal their numeric histories. Use the first attached cords to predict which field receives the delayed input from position 6 through 5. Predict the field with a multicoloured attachment. Record a tie or missing field as unclassified. Then expose the numbers and test both assignments against the equations, keeping every failure. A reliable reversal would count against the cue. [A standalone archival search prompt](archive-search.md) describes a complementary test with documentary evidence.

## Reproduce

Run `python openings.py` with [openings.py](openings.py) and the [pinned master CSV](https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv) together. Python 3.11 or later, standard library only. See [input checksums](README.md#reproduce). The script uses `tipo=p`, levels 0 and 1, the literal `color` field and the unmodified `valor` readings. A single code is an uninterrupted sequence of uppercase letters or digits. Skip a field with no attachments or an empty colour. P and M in the output mean plain and mixed.

The six-cord accounting precedents include [Marcia and Robert Ascher (1972), pp. 295–296](https://www.jstor.org/stable/41133342) and David Bonilla, *La cuenta de la cuarta cuerda y las secundarias como salidas en khipus de Santa y Paracas*, v1.1, 24 November 2026 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)). Bonilla already compared subsidiary colours by position, studied different rates of turnover and reported the five-step fourth-position calculation. See his `COLOR_SECUNDARIAS.md`, `POBLACION.md`, `CUENTAS.md` and P304.

The starts follow Bonilla's `p231_consenso.csv` with [the UR090 colour cut](santa.md). UR087 uses every fourth row. UR089 uses three ten-row sections separated by gaps. UR088, UR090 and UR091 each supply one sequence. The two Paracas objects are separate comparisons. I tested the colour contrast at the first attachments, the run of exact offsets and the bounds on original stock. Priority for these tests has not been established.
