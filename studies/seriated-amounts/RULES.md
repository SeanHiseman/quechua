# Rules, fixed on 2 January 2027 before the main test

This re-checks a published result (Clindaniel 2019, ch. 5: khipus with repeating colour sequences, "seriated", hold larger
amounts than "banded" ones). It is not a new discovery.

## Not blind

Known when these rules were written: his result; the reproduction of it with `clindaniel.py` (his classes, his measure,
split by class); the numbers of cords by class; and, in `power.py`, the spread of the new measure with both classes pooled.
Not computed: any new measure by class.

## Data

Open Khipu Repository 2.1.0, `data/khipu.db`.

- Pendants: cords with `CORD_LEVEL` 1 whose `CORD_CLASSIFICATION` is not T, K or M, ordered by `CORD_ORDINAL`, then `CORD_ID`.
- Amount of a cord: the sum of `knot_value_type` over all its knots.
- Colour of a cord: from `ascher_cord_color`, rows with `PCORD_FLAG` 0, the row with the lowest `COLOR_RANGE` (then lowest
  `color_id`): `FULL_COLOR`, or `COLOR_CD_1` if that is empty; no row gives an empty string.
- Colour group (Brezine): split the colour string at every character that is not a letter or the digit 0, keep the codes
  in the table, replace each by its group, join with commas (nothing kept gives an empty string). Table, group: codes.
  A1: W; R2: PK; R3: RM SR; R4: VR; N3: SB R0 0R; N4: R; Y2: YY; Y3: SY 0Y; G2: PG; G3: GG; G4: DG 0D VG YG GR; H2: BL; H3: BG PB GL; H4: TG VB LC; B2: YB BY AB RL GB; B3: FR 0B MB LB BS B RB NB EB; B4: CB BD HB BB KB RD PR DB; L2: 0G; L3: G G0; L4: 0L D0; M2: LG; M3: RG MG LA; M4: GY LD GA KG; Z5: FB 0K LK.

## Classes (the thesis's code, as printed)

For a khipu with n pendants and their colour groups in order:

- **Passes banding:** cut the sequence into runs of identical strings. **Leave out the last run.** The cords in the
  remaining runs of 3 or more, divided by n, exceed 0.5. (The printed code drops the last run; its text does not say so.)
- **Passes seriation:** take each pair of neighbouring strings that starts at positions 0 to n-3. For that pair, find all
  positions 0 to n-2 where it occurs; adjacent positions count as one occurrence. Seriated if any pair has more than 4.
  (The two colours of a pair may be the same.)
- **banded** = passes banding only; **seriated** = passes seriation only; otherwise both or neither.

## Sample

Khipus classed banded or seriated that have at least 5 pendants with a non-zero amount.

## Main test

- Measure z: the expected value of log10 of the largest of 5 amounts drawn without replacement from the khipu's non-zero
  pendant amounts. Exactly: sort them v_0 <= ... <= v_(m-1); z = sum over i from 4 to m-1 of C(i,4) log10(v_i) / C(m,5).
- Family: the find place (`PROVENANCE`, lower case, without `?` and quotation marks, trimmed). If empty or "unknown", the
  museum (`MUSEUM_NAME`, treated the same way); if that is empty or unknown too, the khipu alone. Known sum links and
  copies (Puruchuco, Inkawasi, Leymebamba) lie within one place, so this also keeps linked khipus together.
- Model: least squares z = a + b x seriated + c x log10(n). Standard errors clustered by family (CR1:
  factor G/(G-1) x (N-1)/(N-p), p = number of coefficients). Two-sided p from Student's t with G-1 degrees of freedom;
  95% interval b +- t x se with the same t.

## Verdicts

Half the thesis's effect on this measure is 0.256 (its standardised difference 0.639 x the sd of z, 0.802, / 2).

- **The claim stands:** b > 0 and p < 0.05.
- **Explained by length:** not the above; the upper end of the interval is below 0.256; and the thesis's own measure
  (log10 of the largest pendant amount), on the same khipus with the same families and **without** the length term,
  gives b > 0 with p < 0.05.
- **Cannot tell:** anything else.

Power (`power.txt`): 99% to pass at the thesis's effect, 62% at half of it; with no effect, 3% pass and the "upper end
below 0.256" condition holds 62% of the time.

## Side checks (reported, none changes the verdict)

Same sample, model and families unless said.

1. z replaced by log10 of the median non-zero amount.
2. K = 10 instead of 5 (khipus with at least 10 non-zero amounts).
3. Broken cords (`TERMINATION` B or R) treated as amount 0 (sample again needs 5 non-zero).
4. Thesis's measure (log10 largest) with the length term.
5. The length term replaced by indicators for the quarters of n in the sample (cut points as Python
   `statistics.quantiles(n, n=4)`, a value equal to a cut point goes to the lower quarter). Also the plain difference in
   mean z in each quarter.
6. Each khipu weighted by 1 / (number of sample khipus in its family).
7. Within family: only families holding both classes; z, seriated and log10(n) each minus their family mean; no
   constant; p = 2 in the CR1 factor. Also the sign of the seriated-minus-banded difference in mean z in each family
   with at least 3 of each.
8. Fake labels. All khipus with pendants and a non-zero amount. Shuffle the order of each khipu's colour groups (colour
   mix and length kept) and label it 1 if it passes seriation, else 0; 200 shuffles. Compare with the real order: (a)
   the slope of a logistic regression of the label on log10 of the largest amount, (b) the difference in mean z between
   label 1 and label 0 (khipus with z).
