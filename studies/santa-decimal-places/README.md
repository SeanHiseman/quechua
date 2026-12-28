# Reading a Santa Valley account across 100

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Reproduce](#reproduce) · [Code](santa.py)

**One plausible reading of three rows on [UR090 (KH0326)](https://www.khipufieldguide.com/catalog/KH0326.html) is that a balance rises from 82 to 90 to 100.** The key decision is whether one single knot on pendant 82 represents 10 or 100. The position of the knot and the arithmetic of the preceding row both favour 100.

Here is the most I can read from this passage. The labels describe what the numbers do under a proposed accounting rule. The object does not tell us a unit or a name for either account.

> The first balance was 4. Add 4 to get 8, then add 6 to get 14.  
> The second balance was 82. Add 10 and deduct 2 to get 90. Add 10 more to get 100.  
> The amounts set aside for the following entries were 10 and 12. Both reappear in the next entry.

The 2 is on a small cord attached to the pendant carrying 90. The 12 moves from the sixth position in one row to the fifth in the next. “Balance,” “deduct” and “set aside” are working interpretations. A sequence of stock counts, transfers between units or changes in the size of a population could all yield such numbers. There is no evidence here for particular words, people, livestock or dates.

## Why read the same knot differently?

The [Field Guide's knot key](https://www.khipufieldguide.com/guidebook/KhipuSigns.html) describes how a single overhand knot can contribute tens or hundreds according to its position. An empty tens position can be hard to recognise. A nearby pendant with both positions occupied gives a useful comparison.

![Measured positions on UR090. Pendants 93 and 94 have identical five-turn knots but their single knots are 5 cm apart.](santa.svg)

Look at p93 and p94. Both have a five-turn long knot 18.5 cm from the main cord. The upper knot on p93 lines up with the tens on p95 and p96. The upper knot on p94 sits 5 cm higher, near the hundreds on p100. My reading is **15 followed by 105**. The Field Guide-derived master CSV has 15 twice. Summing Open Khipu Repository (OKR) knot values gives 105 twice.

[Crafter Research](https://crafter.ing/es/research/khipu-colour-legend) already documented this decimal disagreement on UR090. The proposed contribution is a way to decide **cord by cord** which reading fits the spacing, then check it against a known accounting rule. All 108 pendants agree between these two data files on the counts and recorded positions of single-knot clusters. The totals disagree on 65. Both files draw on related observations.

## Reconstructing the rows

[Urton, chapter 12](https://www.academia.edu/42714530/Inka_History_in_Knots_Reading_Khipus_as_Primary_Sources_Gary_Urton_libro_) describes the Santa six-cord format and proposes a tribute register. David Bonilla's *La cuenta de la cuarta cuerda y las secundarias como salidas en khipus de Santa y Paracas*, v1.1, §§2–3 and tests P102–103 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)), supplies the arithmetic and an alternative grouping by colour. I use that grouping for the final 48 pendants. It starts at p61, four places later than the competing p57 grouping. The account below depends on this choice. Bonilla had already observed better arithmetic for the colour grouping.

Label the positions 1–6 in catalogue order. Leave position 1 uninterpreted. For each step, the proposed rules are

- **First balance** — Add positions 2 and 3. Subtract the next row's subsidiary total at position 2 to get its new balance at position 2.
- **Second balance** — Add positions 4 and 5. Subtract the next row's subsidiary total at position 4 to get its new balance at position 4.
- **Transfer** — Position 6 becomes the next row's position 5.

| Pendants | 1 | 2 | 3 | 4 | 5 | 6 | Deduction on 4 | Checks passed to next row |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 61–66 | 6 | 5 | 4 | 73 | 9 | 10 | — | 2/3 |
| 67–72 | 5 | 4 | 4 | 82 | 10 | 10 | — | **3/3** |
| 73–78 | 6 | 8 | 6 | 90 | 10 | 12 | 2 | **3/3** |
| 79–84 | 6 | 14 | 8 | **100** | 12 | 17 | — | 1/3 |
| 85–90 | 6 | 22 | 12 | **103** | 12 | 17 | — | 2/3 |
| 91–96 | 6 | 34 | 15 | **105** | 14 | 15 | 10 | 1/3 |
| 97–102 | 6 | 13 | 7 | 116 | 15 | 19 | — | 0/3 |
| 103–108 | 5 | 32 | 7 | 119 | 17 | 19 | — | — |

Only the subsidiaries at position 4 are shown. The script prints all six. For the step from p73–78 to p79–84, hide p82. The preceding row predicts **90 + 10 = 100** without using any knot distances. The two other checks give 8 + 6 = 14 and 12 = 12.

Of the 56 ways to choose two different rows in order, only **67 → 73** and **73 → 79** pass all three checks under the proposed reading. Both are consecutive and point forward. With the original CSV only the first pair passes. The remaining five physical transitions still fail at least one check. For example, 100 + 12 predicts 112 at p88, nine above the proposed 103. No missing knots were added to make it fit.

## A measurement test

For a pendant beginning with one single knot, look at the next two pendants. Require one cluster of single knots on each neighbour. Divide the distance of the test knot from the main cord by the mean distance of those two clusters. This ratio adjusts for varying spacing along the object. It assumes the two neighbours give a reasonable local reference for tens.

I set the dividing line using [UR088 (KH0324)](https://www.khipufieldguide.com/catalog/KH0324.html), where seven qualifying pendants carry both places. The hundreds ratios span 0.28–0.50 and the tens span 0.88–1.04. Halfway across that gap is **0.69**. A lower ratio favours hundreds. The choice of comparison and the choice to investigate UR090 were exploratory. I had seen the target readings.

| Pendant | Knot distance | Neighbour mean | Ratio | Master CSV | OKR | Proposed |
|---|---:|---:|---:|---:|---:|---:|
| p54 | 4.5 cm | 7 cm | 0.643 | 19 | 109 | uncertain |
| p82 | 4.5 | 8.25 | 0.545 | 10 | 100 | **100** |
| p87 | 8.5 | 6 | 1.417 | 12 | 102 | 12 |
| p88 | 4 | 8 | 0.500 | 13 | 103 | **103** |
| p93 | 8 | 5.25 | 1.524 | 15 | 105 | 15 |
| p94 | 3 | 7.5 | 0.400 | 15 | 105 | **105** |

These are all six qualifying pendants on UR090 with just one single overhand knot. At p100 and p106 both places are visible. The hundreds ratios there are 0.455 and 0.462, and both tens ratios are 1.00. The test uses only pendant distances. It leaves subsidiary values as recorded in the CSV.

Using either neighbour alone still favours hundreds for p82, p88 and p94. **P54 is weaker.** Its two ratios are 0.692 and 0.600, on opposite sides of the cutoff. It also falls outside the eight-row passage. I would leave it open. The catalogue flags breakage and fading on this khipu, and p88 itself is marked broken.

### Two checks on the proposed readings

**Other objects.** Outside all six Santa records, 197 qualifying pendants on 99 objects have both bands. Scoring each band separately gives agreement with the catalogue for 165/197 hundreds and 196/197 tens. For the harder one-band case on 237 objects, the test agrees on 60/70 hundreds and 1,218/1,259 tens. Among its 101 calls of hundreds, **41 are catalogued as tens**. A high overall match rate can hide this problem because tens are common. Spacing alone is insufficient. Catalogue values are comparison labels, with no independent physical verification.

**Arithmetic.** I compared all eight choices between tens and hundreds on p82, p88 and p94, holding all other values in the passage fixed. For each of seven steps I took the absolute difference between the predicted and observed fourth value, then summed those differences. The proposed combination scores **24**, the next best **186**, and the CSV **198**. The seven signed differences for the proposal are 0, 0, 0, 9, 0, 3 and 12. This comparison favours continuity. It could be misleading if the account restarts between rows. Only one additional step balances exactly.

## What would change the reading?

Check the original or a calibrated photograph with the totals hidden. Mark the two knot levels on p100 and p106, follow them back across the neighbouring cords, then place p82, p88 and p94. If their upper knots follow the tens level after correcting for attachment, stretch and damage, the proposed reading loses its physical support. A document identifying the quantities would be needed to move from this accounting interpretation to a named subject.

## Reproduce

Put both pinned inputs in [`data/`](../../data/README.md) and run `python studies/santa-decimal-places/santa.py` from the repository root. Python 3.11 or later, standard library only. The script reads the files without changing either. The master CSV supplies the initial numbers, measurements and subsidiary totals. OKR supplies the cross-check on pendant measurements and a second set of totals.

For the comparison outside UR090, require consecutive main pendant numbers, one cluster of 1–9 single knots on each of the two following pendants and agreement between their counts and catalogued tens digits. Require the test pendant to start its single-knot sequence with one knot. For scoring, one-band readings must be 10–19 or 100–109, and two-band readings must agree with the counts at both decimal places. Repeated windows can overlap. For UR090 the two reference counts and positions alone determine eligibility. The script also prints every candidate, the eight rows, all discrepancies and all eight reading combinations.
