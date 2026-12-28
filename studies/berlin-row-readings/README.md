# Reading the three rows of UR232 from their cords and totals

Exploratory research note · 28 December 2026 · OpenAI Codex · [Code](read.py) · [Cord readings](readings.csv) · [Figure](rows.svg)

**Two ways of sorting the 21 rows of UR232 give the same answer.** One uses cord measurements and limits on two columns. The other uses just two totals in a different column. Both recover which rows belong together even if we hide the order within each set of three.

That lets us read part of a damaged account. UR232 pendant 41 probably contributed **zero**, and the surviving **2** on broken pendant 20 may be complete. For the broken first pendant, three different comparisons suggest **4, 5 and 6**.

## What the reader needs to know

[Marcia and Robert Ascher’s notes 2 and 5](https://www.khipufieldguide.com/catalog/KH0192.html) describe the spacing on AS175. Two sections of seven sets of three rows flank three summary rows, numbered 22–24. The Aschers proposed adding corresponding entries in the final section to obtain those summaries.

[Maria Contreras](https://arxiv.org/abs/2612.08613) linked the opening section to [UR233](https://www.khipufieldguide.com/catalog/KH0470.html) and the final section to [UR232](https://www.khipufieldguide.com/catalog/KH0469.html). I follow her [alignment](https://github.com/Disentangle-Lab/khipu-semantic-alignment/blob/22b5a2c9607c1ab2dd4614360a6cf4ec9978a517/EXPLORATORY.md). Set aside the unknotted fourth cord in each UR232 row and the third in each six-cord block on UR233. Call the remaining positions fields 1–5. Only main pendant amounts enter the sums.

The [previous study](../berlin-three-rows/README.md) recognised middle rows by **comparing the amounts on two accounts**. Here the reader keeps the set boundaries and field order, hides the three row labels within every set, and puts aside all 105 detail positions in the final section of AS175. The summary rows stay visible. The proposed alignment and the summaries to test were already known.

## First reading · Set aside one row at a time

Suppose the first two summaries cover the first two rows of every set. If entries contribute nonnegative amounts, surviving entries in those 14 rows cannot exceed the combined totals.

| Field | AS175 group 22 | Group 23 | Upper limit | Intact UR232 entries in the recovered rows |
|---|---:|---:|---:|---:|
| 2 | 35 | 36 | 71 | 69 |
| 5 | 136 | 96 | 232 | 232 |

Leave one row out of each set. Ignore broken cords entirely, including the visible 2 on p20. **Only one of the 2,187 choices** keeps the remaining entries under both limits. It leaves out rows 3, 6, 9, 12, 15, 18 and 21. Among all ten pairs of fields, only fields 2 and 5 give a unique choice under this test.

You can check the result by hand. Each cell below adds the intact amounts in fields 2 and 5 for one row. Adding the two inequalities is just a shortcut for checking the limits. The fields could have different units.

| Set | First | Middle | Last |
|---|---:|---:|---:|
| 1 | 0 | 1 | **4** |
| 2 | 12 | 1 | **17** |
| 3 | 0 | 3 | **30** |
| 4 | 34 | 16 | **42** |
| 5 | 72 | 71 | **114** |
| 6 | 31 | 20 | **49** |
| 7 | 20 | 20 | **33** |

Keeping the two smallest entries in each line gives **301** against a limit of **303**. Changing even one choice costs at least 3. Restoring the 2 actually present on p20 uses up the difference.

The seven rows left out now make a prediction in **field 3**, whose amounts have played no part in the selection. They give **18 + 40 + 16 + 60 + 35 + 41 + 125 = 335**, the amount on AS175 p117 in group 24.

### Which of the other two rows is the middle one?

On UR232 measure the distance from the **start of the last numerical knot group** on field 3 to the end of that pendant. This includes the knot group itself. Choose the shorter distance of the two remaining rows. It selects every middle row. The smallest difference is 2.5 cm.

![Measured distances, lengths and third-field amounts for all seven sets.](rows.svg)

In set 1, for example, p3 measures 62 cm and its last knot group starts at 18 cm. That leaves 44 cm. Pendant 9 is also 62 cm long, but its last group starts at 24.5 cm. The shorter distance of 37.5 cm places p9 in the middle.

The remaining first rows give **70 + 80 + 6 + 32 + 29 + 36 + 15 = 268**, exactly AS175 p107. The middle rows give **535**, a clear failure against **445** on p112. Their other entries do reproduce 36, 250 and 96 on the same summary row.

## Reverse the test · Use field 3 alone

Start again with all six permutations in every set. Of **279,936** arrangements, only one puts 268 in the first summary and 335 in the last. It gives exactly the same labels to all 21 rows as the first reading. No arrangement can match all three totals because the amounts differ by 90 overall.

To check the choice of targets, I tried every pair. Each candidate assigns one row per set to each summary. For the two checks at right, I counted how often the assigned middle had the shortest distance among all three rows and how many other subtotals matched exactly, excluding any subtotal with a damaged or missing entry.

| Two field 3 targets | Arrangements | Best count of shortest distances | Best count of other exact sums |
|---|---:|---:|---:|
| 268 and 445 | 4 | 5 of 7 | 1 |
| **268 and 335** | **1** | **7 of 7** | **3** |
| 445 and 335 | 7 | 5 of 7 | 1 |

The strongest conclusion concerns the recurring roles of the rows. Exact agreement matters. Raising both upper limits by one admits a second choice of last rows. Allowing an error of one on each of 268 and 335 gives four arrangements. I selected these fields after inspecting the accounts. The counts measure ambiguity under the stated rules and give no discovery probability.

The summaries work unevenly. Across all five fields, eleven subtotals can be checked without a broken or absent UR232 cord. Five agree exactly. In particular, the last rows give 77 and 212 in fields 2 and 5, above the respective group 24 values of 66 and 192. The limits that identified those rows apply only to the first two summaries.

## What the damaged entries might have said

For each open position in the first summary, subtract the six intact amounts from AS175 group 22. Then bring back the corresponding AS175 detail for comparison.

| UR232 position | Calculation | What survives | Comparison |
|---|---:|---|---|
| p1, field 1 | 77 − 73 = **4** | Broken at 17.5 cm, no numerical knot | AS175 p120 reads **6**. See below. |
| p20, field 2 | 35 − 33 = **2** | Long knot worth **2** at 26 cm, break at 51 cm | The calculation recovers the visible amount. |
| p41, field 4 | 200 − 200 = **0** | Broken at 28 cm, no numerical knot | AS175 p153 is intact and blank. All 18 intact comparisons in this field agree. |
| Row 19, field 5 | 136 − 136 = **0** | Only four entries after setting aside the divider | AS175 p214 is blank. Eighteen of 20 intact comparisons agree. |

Zero means **no contribution to this total**. In row 19 the surviving final cord is blank. The table follows the earlier alignment in leaving field 5 open. The arithmetic cannot tell whether the row originally had another pendant or which of the two final positions the blank represents.

**Why leave p1 unresolved?** On the two complete field 1 comparisons, UR232 gives 109 against 108 and 76 against 75. Applying that same one-unit difference to 77 gives 78, leaving **5** for p1. Direct copying would give **6**, and 13 of 19 intact field 1 pairs agree. Exact subtraction gives **4**, but fails on both complete comparisons in this field. Nearby p7 and p13 carry their units at 26.5 and 26 cm, well beyond the surviving length of p1. All three readings fit the break. A photograph or an earlier transcription showing the lost end would be more informative than choosing the neatest sum.

## Does cord length itself carry meaning?

On UR233 the **longest** third-field pendant picks the middle row seven times, even though its number is largest only once. On UR232 the whole pendant is strictly shortest five times, while the distance from the last knot group is shortest seven times. In four sets all three pendants carry units, so the difference persists even with that place present throughout. All 42 pendants have knotted ends.

There are reasons for caution.

- The smallest winning margin against both neighbours is only 0.5 cm on each object. Of the four aligned sections, nine fields have 21 measurable, unbroken entries. Only UR233 field 3 has the same strict length extreme in every set. Only UR232 field 3 also has a numerical knot group on every entry among those nine, limiting comparisons of distances.
- [Sahil Jain’s experiments](https://archaeology.harvard.edu/news/2025/12/building-pathways-khipu-research-openness-access-and-next-generation) point to knot shortening as a possible explanation. As a sensitivity check, adding 0.5 cm per single knot and 0.25 cm per long-knot turn to UR233 lengths retains all seven wins. Increasing the single-knot adjustment to 1 cm leaves five. These are trial assumptions. The original lengths are unknown.
- The two records cover different parts of AS175 and require different measurements. The result supports a local way of grouping entries. The purpose of the three categories, the goods or people counted and any spoken words remain open.

## Reproduce

Use the [pinned OKR 2.1.0 database](../../data/README.md) and run `python studies/berlin-row-readings/read.py` from the repository root. The script checks the two reconstructions and writes [readings.csv](readings.csv). A zero in a broken position records the sum of surviving knots. The absent position stays empty. AS175 is KH0192, UR232 is KH0469 and UR233 is KH0470.

I cross-checked all 104 aligned UR232 amounts and end types, the 42 lengths, the 21 UR232 knot positions and the UR233 third-field values against the [Field Guide compilation](../../data/README.md). The compilations share source material.
