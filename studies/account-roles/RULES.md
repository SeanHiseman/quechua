# Rules for the account-roles test

Written 31 December 2026 by Claude Code. Part 1 was written before the script was first run. Part 2 was added after the arithmetic (steps 1 to 3) and before any colour was tested. Hashes are in [FROZEN.sha256](FROZEN.sha256).

## Part 1. Arithmetic, no colour

**Rows.** UR118 and UR119: recorded groups of six pendants, compared only when exactly one single cord separates them. UR087 to UR091: the row starts in [santa-balances](../santa-balances/openings.py). UR092: sixes counted from p1. Rows with no knots on any main cord are left out and break the sequence.

**Equations** from one row to the next, with side(p) the recorded knots on cords tied directly to p:

- A: 2 + 3 = next 2 + side(next 2)
- B: 4 + 5 = next 4 + side(next 4)
- C: 6 = next 5 + side(next 5)

**Blank cords.** An equation that needs a knotless main cord is left out. Second run: unbroken knotless cords count as 0.

**Score.** Number of exact equalities. UR087 and UR092 are known to skip rows, so for those two the score is the best over skips of 1 to 5 rows, in the shuffles as well.

**Two scrambles**, 10,000 each:

- *Rows*: whole rows change places within their sequence.
- *Amounts*: balances and all side cords stay put. The outgoing amounts 3, 5 and 6 move together to another row. This is harder to beat, because it keeps slow drift in the balances.

**Gate.** Paracas (UR118 and UR119 pooled) must beat both scrambles at p < 0.01. If not, stop. Santa (six khipus pooled) has the same bar. If only Santa fails, go on without it. A single khipu is used for roles only if it reaches p < 0.05 on both.

Equation A is also reported alone, because "position 3 = amount added" rests on it.

**Search of other khipus** (written after the gate, before the search was run). Position numbers are not assumed. For every row width from 3 to 12, recorded groups are cut into rows from their first cord, single cords are skipped, and any other mismatch in size breaks the sequence. At least six rows are needed. For every ordered pair of positions (i, j) and both reading directions, count rows where

- i + j = next i + side(next i), with i and j both knotted.

The khipu's score is its least likely pair (binomial tail against the match rate over all pairs of rows, at least 3 hits). The same maximum is taken in every shuffle, so trying many pairs is paid for. Scrambles are the same two as above, up to 20,000 each, stopping early once 20 shuffles have matched the real score.

- **Fresh account:** the larger of the two p-values passes Benjamini-Hochberg at 5% over all khipus searched, one khipu per copy family.
- **Candidate:** larger p < 0.01 without passing. Listed, and used only as a second-rank check.
- UR118, UR119 and UR089 are in the search as a check that it can find known accounts. They are not fresh.

**Added after the first search** had found no fresh account, before running the addition. The first search looked only for "balance + amount". The same search is now also run for "carried forward", k = next j + side(next j), k and j in different positions. It counts as a second set of tests, so Benjamini-Hochberg covers both sets together.

**After the second search, before roles were assigned.**

- Several khipus pass on "carried forward" alone. A carry is only a repeated number unless a side cord takes part, and on some of these khipus equal neighbours are as common everywhere else. So a khipu counts as a fresh account only if it passes on "balance + amount". None does.
- *Shuffle count.* The "balance + amount" results between p = 0.005 and 0.02 are rerun with 20,000 shuffles, because the candidate line (0.01) falls there.

**Roles from arithmetic.** In each run of rows, every order of the six cords in every row is allowed, side cords staying with their parent. The best set of orders has the lowest total cost. Each equation costs log2(1 + miss), and so does "first cord = next first cord". An equation with a knotless cord costs the khipu's average for a wrong pairing. The method never sees a cord's position. For each cord, compare the best total with that cord in each role. The gap between its best and second-best role is its margin.

- *Clear* means a margin of at least G bits. G is the smallest whole number for which at most 5% of clear cords are wrong on simulated accounts. These have the real amounts, side cords and sizes of miss, with roles known. Everything else is a tie and is only counted.
- *Decisive* means clear, and the role differs from the catalogue position.
- Used on khipus that passed the gate singly: UR118, UR119, UR087, UR089, UR090, UR091.

**Added after the first role run**, still before any colour. The method above ("blind") found only 16 clear cords, G = 6, two of them decisive (UR118 p71 and p72). A second method ("one row") reorders one row at a time and takes its two neighbours in catalogue order, which the gate supports. Costs, margin rule and the 5% limit are the same. Its simulated accounts also have two cords exchanged in one row in ten, so that wrong calls caused by a disordered neighbour are counted. A cord is *clear* if either method makes it clear and the other does not make it clear in a different role.

## Part 2. Colour

Written after steps 1 to 3 and before the script was run on any real colour.

### Already seen

From the brief and the earlier studies:

- **The pair.** On UR118 and UR119 the pair (W:AB or W:MB, with W:KB) sits on exactly one cord in 26 of 42 groups of six: position 3 in 24, position 4 at UR118 p5 and p70. It is never on position 5 or any other cord. So no other cord outside position 3 can bring new support, whatever its role. In four groups of eight it appears twice, both on position 4 (UR118 p98, UR119 p105).
- **Half of the pair** (W:AB or W:MB alone) is in position 3 in 31 of 34 cases.
- 28 of the 38 cords with the pair in the whole file are on these two khipus. Ten other khipus have one each.
- **Santa.** The first side cords are plain on position 2 and mixed on position 4 in ten sequences of ten. UR118 agrees and UR119 reverses.
- The findings of the five Spanish reports.

From steps 1 to 3, without colour:

- All knot values, and how many side cords each position has. Cords with two or more side cords are commonest at position 3 on Paracas and on Santa alike.
- No fresh account with side cords. UR045 is the one new candidate, and its "amount" cords have no side cords, so it cannot test a side-cord sign.
- Twelve decisive cords besides p70. In simulated accounts a decisive call is right 89% of the time at a margin of 6 bits or more, but 25% to 59% below that. Only UR118 p71, p72 and UR091 p41 reach 6 bits, and none concerns position 3.
- The colour code was tried on shuffled colours only. That showed the first version of the decisive test passing on noise, because it reacted to which cords have side cords. It was replaced. Each test now gives 1% to 6% false alarms at p < 0.05.

### Signs

A cord carries the sign if its direct side cords include:

| Sign | Definition | Side cords needed |
|---|---|---:|
| pair | W:AB or W:MB, and W:KB | 2 |
| half | W:AB or W:MB | 1 |
| differ | two different colours | 2 |
| mixed | a colour code with more than one part | 1 |
| as parent | the main cord's own colour | 1 |
| own | a colour on no other side cord in the row | 1 |

The last four compare colours without naming them, so they can be used across khipus.

### Tests

1. **Role test.** "Amount added" is the role of positions 3 and 5, "balance" of 2 and 4. A sign of amounts added must be commoner on 3 *and* 5 than on 2 *and* 4, in all four comparisons. A sign of balances must be the reverse. p is the largest of the four. Only cords with the same number of side cords on the same khipu are compared (exact). Paracas and Santa separately, decisive cords left out, Holm over 12 (six signs, two roles).
2. **Position 3 alone.** The sign is commoner on 3 than on 2, 4 and 5, all at p < 0.05.
3. **Decisive cords.** Log-odds of role over position, each call weighted by how often such calls are right. p < 0.05 supports role.
4. **Within position 3** on Paracas. If the sign says "this is an amount added", equation A should fit better in rows that have it. Position cannot explain a difference here. One-sided, 10,000 shuffles, sign "pair" first, the others exploratory.

Also printed, as description only: where the pair sits in groups whose largest cord is not fourth.

### Can the tests see a sign? (planted signs)

| Test | Planted sign | Found |
|---|---|---:|
| Role, one side cord needed | 85% on 3 and 5, 5% elsewhere | Paracas 92%, Santa 99% |
| Role, one side cord needed | 60% against 20% | Paracas 4%, Santa 12% |
| Role, **two side cords needed** | either strength | **0%** |
| Role, sign on position 3 only | either strength | 0% (no false passes) |
| Position 3 alone, one side cord needed | 85% on 3, 5% elsewhere | Paracas 88%, Santa 100% |
| Decisive cords | 80% of amounts added to A | 28% |
| Within position 3 | 90% of good fits, 30% of bad | 81% |
| Within position 3 | 80% of good fits, 50% of bad | 36% |

So tests 1 to 3 **cannot tell** for the pair itself, whatever they show. Only test 4 can.

### Reading the result

- **Supported:** passes test 1 in one archive after Holm, and in the other at p < 0.05 in the same direction, and test 3 does not point the other way at p > 0.95 with power of at least 50%.
- **Local habit:** passes test 1 or 3 on Paracas only, or, for the pair, test 4 at p < 0.05.
- **Position only:** passes test 2 and not test 1, and test 1 had at least 80% power for a strong sign of that kind.
- **No link:** no position differs from another at p < 0.05, where a strong sign would have been found at least 80% of the time.
- **Cannot tell:** anything else. A failed test with less than 80% power is always "cannot tell".
