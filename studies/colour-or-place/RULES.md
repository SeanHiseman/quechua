# Rules, fixed on 2 January 2027 before the real test

## Question

On a khipu whose groups repeat one colour sequence, some groups leave a colour out, add one or change the order. On the
cords that are then off their usual place, does the amount follow the **colour** or the **place**?

## Not blind, and not new in every part

- An earlier study in the public project *What the khipus add up to* (dariodemh/quipus v2.1.2,
  `analisis/ds/n_color_posicion`) asked which of colour and place carries value. Its exchange test (two groups with the
  same colours in another order; 172 pairs, 22 khipus) found that place fits better, and that the only lean to colour came
  from one khipu (UR1140); without it p = 0.575. We read this before writing these rules. It did not use groups that
  leave out or add a colour (it compared groups of equal size).
- Before these rules we counted khipus and irregular groups without looking at amounts, and read the amounts of the
  **regular** groups (their column pattern), which does not separate colour from place. No amount of an irregular group
  was used.

## Data

Open Khipu Repository 2.1.0, `data/khipu.db`.

- Pendants: `CORD_LEVEL` 1, `CORD_CLASSIFICATION` not T, K or M, `CLUSTER_ID` present. A group is one `CLUSTER_ID`; its cords
  are in the order `CORD_ORDINAL`, `CORD_ID`. Place = position in the group, counted from the first cord.
- Colour: from `ascher_cord_color`, `PCORD_FLAG` 0, the row with the lowest `COLOR_RANGE` (then lowest `color_id`):
  `FULL_COLOR`, or `COLOR_CD_1` if empty; remove bracketed text and surrounding spaces. No row gives an empty string.
- Amount: sum of `knot_value_type` over the cord's knots. y = log10(1 + amount).
- Broken cords (`TERMINATION` B) keep their place and colour but their amount is not used.
- **Template** T of a khipu: among the group colour sequences with at least 3 cords, all colours different and none empty,
  that occur exactly in at least 3 groups, the one with the largest (number of groups x length); ties by the larger tuple.
  K = its length. **Regular** groups are those equal to T.
- **Irregular** group: not equal to T; the colours it shares with T are at least 2 and none occurs twice in the group.
  Its **cells** are cords whose colour is in T (colour column i = index in T) at a place j < K. It is informative if at least
  2 cells have a usable amount and at least one has i different from j.
- **Family**: the find place (`PROVENANCE`, lower case, without `?` and quotation marks, trimmed); if empty or "unknown", the
  museum (`MUSEUM_NAME`, treated alike); failing that the khipu alone.

## Measure

Per khipu, from the regular groups only: subtract each group's mean of y (groups with at least 2 usable cords), then
mu[a] = mean of column a (0 if empty). Residual variance s2 = sum of squared (deviation - mu) / max(1, (R-1)(K-1)), with R
such groups. Weight w = 1 / max(s2, 0.04).

For each informative irregular group, over its cells, centre three things on their own mean in the group: y, the colour
column mu[i], the place column mu[j]. Pool all cells of all khipus and fit, by weighted least squares without a constant,
y = a (colour column) + b (place column). a = 1, b = 0 if amounts follow colour; a = 0, b = 1 if they follow place.

## Tests and verdicts

1. **Family signs** (one-sided, for a > 0): fit y on the place column alone (b0); take the colour column's residual after
   the same weighted regression on the place column; score of a family = sum of w x that residual x (y - b0 x place).
   Flip the sign of whole families, every pattern (up to 16 families, else 20000 random ones, seed 7); p = share of
   patterns whose total reaches the observed total (minus 1e-12).
2. **Placebo** (fake irregularity): give each informative group's cells (j, i) to a regular group of the same khipu drawn
   at random, use that group's amounts at places j, with mu and s2 computed from the other regular groups; refit a.
   Cells without a usable amount are dropped; a group needs 2. p = (1 + draws with a at least the real a) / (1 + draws).
   4999 draws, Python `random.Random(1)`.

- **"Colour"**: p < 0.05 in both tests and a > b.
- **"Place"**: not "colour", the family-sign test for b (the two columns exchanged) gives p < 0.05, and a < b / 2.
- **Cannot tell**: anything else.

Main sample: all kinds of irregularity together (exchanged, left out, added).

## Power (`power.py`, `power.txt`)

Families and groups as they are; amounts of irregular groups simulated from the column effects of the regular groups
(shrunk for their noise) plus resampled residuals. The plausible effect is the keeper's case: the column pattern belongs to
the colour and moves with it, at full strength; half strength is the cautious case.

Result before the real run: "colour" verdict in 100% of runs at full strength and 96% at half strength; under "place" or
no pattern, 0 to 1%. Columns explain a median 0.60 of the within-group variance of y in the regular groups.

## Side checks (reported; none changes the verdict)

1. Only left-out and added colours (no exchange): the part not covered by the earlier study. Underpowered, see `power.txt`.
2. Two exact groups enough for a template instead of three.
3. Broken cords used.
4. Amount 0 (no knots) left out, in regular and irregular groups.
5. Header: the first place (j = 0 and column 0) left out everywhere.
6. Subtotals: a cord whose amount equals the sum of the other pendants of its group (at least 2 others, sum above 0) left out.
7. Copied groups: among regular groups, and among irregular groups, of one khipu, keep one of each identical list of amounts.
8. Mixed or uncertain colours: only khipus whose template colours are plain letters and digits (no `:`, `-`, `%` or other).
9. Leave out one family at a time, and one recorder at a time (letters at the start of `INVESTIGATOR_NUM`): range of a and
   of the family-sign p.
10. Each kind of irregularity alone: a and b.

For checks 4 to 7 the dropped cords are treated like broken ones (place and colour kept).

## What a result would and would not mean

A "colour" verdict would mean that colour marks a category that stays with the amount from group to group within a khipu,
as in the keeper's account (Mariano Pumajulka, 1935, as reported by Hyland 2016). It would not say which category, and it
deciphers nothing.

## Before the real run

A second program (`check.py`) is written from this text alone. Both are compared with amounts shuffled among the pendants
of each khipu (the shuffle is done by a small shared file, `shuffle.py`). Then checksums, then one real run.
