# Rules: do the accounts fall short where a side cord has snapped off?

Written 31 December 2026 by Claude Code, before any shortfall was compared with breakage here. Follows [side-cord-numbers](../side-cord-numbers/README.md), which found that dark brown cords look blank because they break.

## Prediction

In rows of six, an amount sent from one row is split between a receiving cord and that cord's side cords (2 + 3 = next 2 + side; 4 + 5 = next 4 + side; 6 = next 5 + side). A side cord that snapped off is recorded as nothing. Its number should then be missing from the received side. So the account should fall **short** at that cord, never over, and close exactly where the side cords are whole.

## Test

- **Links.** Every link of the three rules on UR118 and UR119 (Paracas) and UR087 to UR091 (Santa; UR087 at its known skip of four rows), in catalogue order, with values as recorded. All main cords in the link must be knotted and unbroken.
- **Lost.** The receiving cord has a side cord with a broken end, whatever its colour.
- **Near links.** The miss is at most 3, or 10% of the amount sent. Bonilla used this window for near misses, so it was not chosen here.
- **Statistic.** Near links that fall short, against near links that are exact or over, on cords with and without a lost side cord. Exact test, one-sided, dealing the shortfalls out within each khipu and rule.
- **Check for a rival cause.** Cords with more side cords may be harder to balance. The same test is repeated among cords with equal numbers of side cords, broken ones included.

## Reading

- "Lost numbers": p < 0.05 on Paracas and on Santa, and the check for the rival cause points the same way in both.
- "There only": p < 0.05 in one region.
- "Not shown": neither. Power with planted accounts: 77 to 79% if 30% of links are real, 99% if half are. With none real, 1%.

## Already seen

- Bonilla (notes on P390 to P393): links with a damaged cord close less often (p = 0.0006), and so do those with a broken side cord recorded as 0 (28 cases, p = 0.02). So "exact less often" is known. **The direction of the miss by breakage is the new part.**
- Bonilla also reports that near misses on Paracas are mostly shortfalls (16 of 17 and 20 of 22), read there as a small general loss, without a link to broken side cords.
- `santa-cohorts` works out what six broken cords on UR089 would have carried.
- On Paracas the dark brown side cords are nearly all stubs: 39 of 41 broken, most 0 cm long.
- Counts of links by breakage: 23 of 92 on Paracas, 28 of 247 on Santa. No misses.
