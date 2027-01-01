# Rules: do jumps in knot height show khipus made in parts?

Written 1 January 2027 by Claude Code, before either part was run on khipus other than HP037.

On [HP037](../knot-direction/README.md#what-this-means-for-hp037) the knots of cords 18 to 26 sit 3 to 6 cm lower than those of cords 1 to 17, with no overlap, and they are tied the other way. HP037 stays out.

## Part A: which khipus have two stretches?

Each khipu is cut at every cord, and the cut with the best score is kept. The score says how well the heights before and after are separated (rank-sum z, all decimal places together). At least two decimal places must have five cords on each side, and all of them must move the same way. Heights are compared only between numbers with as many digits.

**Luck:** the groups of the khipu are put in another order, 2,000 times. Groups themselves stay whole.

- **Pass:** more khipus below p = 0.05 than luck gives (binomial, 226 khipus).
- **A candidate for two parts:** passes Benjamini-Hochberg at 5% and has a separation of 0.8 or more (nine pairs in ten).
- Heights that drift slowly from one end to the other can pass too. For each candidate I will compare the ten knotted cords before the cut with the ten after it.

## Part B: what happens at a jump?

A jump: between ten knotted cords and the next ten, heights differ by 1 cm or more with a separation of at least 0.8. **Only cords of the same colour and with as many digits are compared**, because report t_espaciado of *What the khipus add up to* shows that the height of the first knot depends on the colour of the cord. Of several neighbouring places, the best one counts.

At jumps, more than at other places of the same kind (between groups or inside one) on the same khipu:

1. is the gap on the main cord wider?
2. do the ten cords before and after share fewer colours?
3. do the ten cords after share more colours and numbers with the first ten of the khipu?

Luck: the jumps are dealt out anew among the places, 4,000 times.

**Pass:** p < 0.05 after Holm correction for four tests (A and the three of B).

## Data and power

| | Khipus | Found |
|---|---:|---|
| A, one khipu, knots moved by 1, 2, 4 cm | 226 | 6, 16, 28 of 60 |
| B1, gap, on 25%, 50%, all khipus | 26 | 8, 27, 60 of 60 |
| B2, colours | 143 | 51, 60, 60 of 60 |
| B3, opening | 120 | 48, 60, 60 of 60 |

B has 322 jumps among 7,061 places. In A a single khipu is easily missed, above all with few groups: HP037 itself has only seven and would get p = 0.19. So A can show that such khipus exist, but not that one khipu has no break.

## Already seen

- At changes of knot direction the heights shift a little more than elsewhere (corrected p = 0.062, [knot-direction](../knot-direction/README.md)). The strongest there were UR050, QU011, UR1113, UR242, UR085 and UR090.
- Two earlier versions of part A missed HP037's own break or had little power. I changed them after looking at HP037 and at planted breaks only.
