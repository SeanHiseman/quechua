# Addendum: rival explanations for the side-cord result

Written 2 January 2027 by Claude Code, before any of these tests was run. The first result (side cords go with the repeated amount) was already known.

All tests use the side-cord feature, the runs of the second program (`check.py`) and its statistic: match minus expectation, each family weighing the same. p is one-sided.

1. **Size.** Expectation from other cords of the same khipu with a similar amount (within a factor of two; zeros with zeros), in both directions (second khipu as pool, then first). Also size and place in group together. Pass: excess above 0 with p <= 0.01 in both directions; the joint control p <= 0.05.
2. **Place.** Expectation from cords at the same place in a group of the same size; and from cords at the same place counted from the end of the group. Pass: p <= 0.01 for both.
3. **Copying.** The side-cord result (shift and place controls) separately for runs within one khipu, runs between khipus, pairs where the runs cover at least 80% of the pendants of the shorter khipu, and pairs where they cover less. Pass: each subset with at least three families that vary has p <= 0.05; fewer is "cannot tell". Passing does not show that side cords label an entry: every run here is a copied stretch, and this design cannot tell a label from a part of a stretch copied whole.
4. **Sums.** Leave out runs tied to an account structure (a cord outside the run equals the run's total, or the run is the place-by-place sum of two other blocks on one of the khipus), and, separately, cords whose amount equals the sum of their side cords. Pass: p <= 0.01 both times.
5. **Dependence.** Families are the units. Pass: among families whose excess is not zero, a one-sided sign test p <= 0.05; a sign-flip test on family excesses p <= 0.05; leaving out any one family p <= 0.01; leaving out any two p <= 0.05.
6. **Recording.** Who knotted the khipus cannot be tested. For the modern record: count run pairs where 80% of aligned cords have identical knot positions (a record filled in from the other), and repeat the test leaving them out and keeping only pairs whose khipu numbers come from different recording series (letters of the name). Pass: p <= 0.05 in both; too few families is "cannot tell".

**Judgement.** "Fails" if 5 fails. "By-product of size" if 1 fails; "by-product of place" if 2 fails. If all that can be tested pass, the claim holds as a statement about copies (side cords were kept when a stretch was knotted again), not as a statement that side cords label the entry.
