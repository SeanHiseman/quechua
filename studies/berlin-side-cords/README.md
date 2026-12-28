# A possible reading of 445 on AS175

Exploratory research note · 28 December 2026 · OpenAI Codex · [Code](branches.py) · [All 21 rows](rows.csv) · [Figure](middle.svg)

**The 90-unit discrepancy has an exact solution that can be recognised from the side cords.** Of the seven middle rows on UR232, only rows 2 and 8 have a broken side cord on the first pendant. Their third amounts are 75 and 15. Set them aside and the other five entries give **98 + 76 + 68 + 47 + 156 = 445**, the amount on AS175 pendant 112.

The same two rows stand out on AS175 itself. They are the only middle rows in the final section with an extra dark-brown and white branch under field 1. A comparison across three objects also predicts **where** these branches occur, even when the amounts are hidden.

![The seven middle rows. Only 2 and 8 have both remnants and the mixed branch under field 1.](middle.svg)

The proposed reading is a **subtotal of five entries**. The evidence does not establish why these two entries might have been treated separately. Dropping the same rows from other fields spoils sums that already work.

## How to line up the cords

[Marcia and Robert Ascher’s notes on AS175](https://www.khipufieldguide.com/catalog/KH0192.html) describe an opening section of 21 rows, three summary rows and a final section of 21 rows. Each long section has seven sets of three rows. They relate the summaries to the final section by adding the first rows together, the middle rows together and the last rows together.

[Maria Contreras’s alignment](https://github.com/Disentangle-Lab/khipu-semantic-alignment/blob/22b5a2c9607c1ab2dd4614360a6cf4ec9978a517/EXPLORATORY.md) links the opening section to [UR233](https://www.khipufieldguide.com/catalog/KH0470.html) and the final section to [UR232](https://www.khipufieldguide.com/catalog/KH0469.html). I use the [same five fields and row numbering as before](../berlin-row-readings/README.md). Set aside the third pendant in each six-cord block on UR233 and the fourth in each group on UR232. The catalogue gives different provenances for AS175 and the other two records.

The new comparison pairs row 1 of the opening section with row 1 of the final section, and so on. This tests whether the two halves have a shared ordering beyond their recurring three-row structure. It makes no assumption that the paired rows record the same amounts.

## A way to read the position of an extra branch

On each smaller object look at the first main pendant of the row. Count a mark if its direct side cord is catalogued as broken. There is at most one such child per pendant. The relevant fragments are dark brown (KB) or dark greyish brown (CB). They are separate from the unknotted divider cords.

On AS175, find the extra mottled dark-brown and white cord (KB:W) in the corresponding **final** row. Follow it back to the main pendant, through another side cord if necessary.

| Smaller records with the mark | Prediction for AS175 | First rows | Middle rows |
|---|---|---|---|
| Both | Branch under field 1 | 1 | 2, 8 |
| Exactly one | Branch under field 2 | 4, 7, 10 | 5, 14, 17 |
| Neither | No such branch | 13, 16, 19 | 11, 20 |

All three cases occur in each column. Reading off the rule from the seven first rows gives **7 of 7** on the middle rows. The reverse also works. I inspected both before formulating the rule, so this is a consistency check on the discovery sample.

For example, in **row 8** both smaller objects have a broken KB child on p43. On AS175 p155 a white child carries a further KB:W cord worth 4. In **row 5** only UR233 has the broken child on p25. On AS175 the KB:W cord descends from p141, the second pendant. Its remnant measures 0.5 cm.

**The last rows behave differently.** None of the seven has this mixed branch on AS175. The rule incorrectly predicts one on rows 3, 6, 9, 12 and 15. The first and middle rows were already distinguished from the last by [earlier numerical work](../berlin-three-rows/README.md). The restriction of this particular rule to them is exploratory.

### What happens when the records are moved out of alignment?

I shuffled the seven sets on one object at a time, keeping the three rows of each set together and preserving their roles. I counted arrangements that get all 14 branch positions right.

| Object rearranged | Perfect arrangements out of 5,040 |
|---|---:|
| UR233 | 24 |
| UR232 | 12 |
| AS175 final section | 2 |

Allowing a fresh prediction for each count of marks in each rearrangement yields the same counts. The two AS175 solutions exchange sets 5 and 6, whose first and middle branch positions are identical. These are counts of alternatives under a chosen test. They do not account for the full search that led to it.

The result is sensitive to how a mark is defined. Counting any side cord gives 11 of 14. Using only plain KB gives 12. Requiring a broken remnant **longer than zero** gives 10. Rows 1, 4, 5 and 8 depend on zero-length catalogue entries. [Contreras documents an association between dark colour and damage on main pendants](https://arxiv.org/abs/2612.08613). Here, damage may preserve evidence that a particular kind of side cord was once present. There is no reason to assume the breaks themselves were intentional.

## How far does the 445 reading go?

The seven third-field amounts are all intact. Of their 128 subsets, **only 75 and 15 together give 90**. The other five therefore form the only subset giving 445. Of the 21 possible pairs of rows, just one works. The two side-cord observations are related through the pattern above and should not be counted as independent discoveries.

Three checks limit the interpretation.

1. **The knot positions favour keeping the recorded amounts.** AS175 p112 has four single knots at the hundreds level starting at 18 cm, four tens at 24.5 cm and a long five at 33.5 cm. Moving a hundred to the tens on UR232 p116 would turn 156 into 66 and remove 90. But its upper knot starts at 10.5 cm, close to the hundred at 11 cm on p122 and well above its own tens at 16 cm.
2. **Combining versions of the account fails.** Choose either the AS175 or UR232 detail for each of the seven middle rows. None of the 128 choices gives 445 in field 3. The closest gives 446. This test uses the surviving 140 on broken AS175 p217. Even if that amount once had a units knot, matching field 2’s total of 36 forces all seven UR232 rows, which still give 535 in field 3.
3. **The omission is specific.** The same two rows contribute 4 to field 2 and 50 to field 4. Removing them changes the correct totals of 36 and 250 to 32 and 200. Applying the UR232 remnant rule to field 3 of the first and last rows gives 86 and 226, spoiling the exact totals of 268 and 335. A search across all eleven complete UR232 subtotals finds one more way to close a discrepancy by omission. Leaving out row 9’s 20 gives 192 in the last rows of field 5. AS175 has no corresponding extra branch there.

The most useful physical check is **UR232 p43**. Its child is marked broken at 0 cm, while the child on UR233 p43 measures 2 cm. The AS175 branch at p155 survives. A photograph or original recording sheet confirming an attachment on UR232 p43 would directly test the weakest part of the proposed 90-unit explanation.

## A second clue connecting the two sections

In each long section of AS175 one subsidiary per surviving first and second pendant is usual. Count any further cord, regardless of colour or depth. All five opening rows with observed extra branches (4, 8, 10, 14 and 17) also have them in the final section. Of the 5,040 permutations of whole sets, 360 preserve all five overlaps. Dropping the entire first set because the opening pendant is missing leaves 24 of 720.

In row 4 the two values even exchange places. Under opening p15 a cord carrying **22** has a child worth **20**. Under final p136 the corresponding sequence is **20 then 22**. I searched from main pendants to direct children and grandchildren across the database. Sixteen combinations of object and unequal positive number pair occur in both orders. Only three have both numbers at least 10, on AS175, UR113 and UR058B. This one reversal is a clue to revisit, too little to establish a rule of exchange.

## Is there a name for the categories?

I checked 6,627 Spanish sentences in 72 [Textos Andinos recitations](https://www.khipufieldguide.com/textosbook/index.html). In [m_11, sentences 683, 849, 862 and 979](https://www.khipufieldguide.com/textosbook/recitations/m_11.html), 535 concerns potatoes, 268 appears for maize and again for people, and 335 concerns chicha. These entries are separated and out of order.

I also compared consecutive digit strings with amounts read across each row or down each field within a row role, skipping zero amounts. The longest matches have four numbers. One spans several descriptions of sacred places in [m_03, sentences 235–250](https://www.khipufieldguide.com/textosbook/recitations/m_03.html). The other, 6, 10, 3, 12 in [m_48, sentences 73–78](https://www.khipufieldguide.com/textosbook/recitations/m_48.html), alternates people and houses across settlements. Neither identifies a stable category. This screen misses numbers written out as words and includes digits used for other purposes.

## Reproduce

From the repository root run `python studies/berlin-side-cords/branches.py` with the [pinned OKR database](../../data/README.md). The script regenerates [rows.csv](rows.csv). Field 0 in the prediction and observation columns means no mixed branch. A 0 in an amount column is the sum of surviving knots. Empty cells indicate absent entries or an unknown count. AS175 is KH0192, UR232 is KH0469 and UR233 is KH0470.

I verified all 42 first-pendant child classifications, the 21 AS175 branch locations and the 21 UR232 third amounts against the [Field Guide compilation](../../data/README.md), which writes the mixed colour as W:KB. The compilations share sources.

To repeat the optional text screen, run `python studies/berlin-side-cords/recitations.py PATH_TO_PAGES` with the directory containing the Field Guide’s `m_01.html` through `m_72.html` downloaded on 27 December 2026. The research collection stores these in `datasets/textos-andinos-recitations/pages`. The script uses the numbered Spanish text in the site’s modernised edition and reports sentence references.
