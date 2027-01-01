# Does a side-cord colour mean "amount added"?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](account_roles.py) · [Reproduce](#reproduce)

**Probably not. The sign follows the third cord of the row, not the job of adding.** Two cords in each row are amounts added, the third and the fifth. The white-and-brown side cord marks the third on khipus from two regions, and never the fifth.

- **What holds up.** Half of the colour pair, a side cord coded `W:AB` or `W:MB`, sits on the third cord on Paracas and on Santa. The Santa khipus played no part in finding it. Reading under the fixed rules: **position only**.
- **What cannot be settled.** The full pair (`W:AB` or `W:MB`, plus `W:KB`) is found on Paracas and not on the Santa rows. It needs two side cords, and fifth cords almost never have two. Reading: **cannot tell**.
- **What was not found.** No side-cord colour marks opening balances. "Carried forward" cannot be tested, because sixth cords almost never have side cords.
- **What stays open.** The third cord may have a job of its own, such as "added to the first account". On these khipus that job and the third place are the same thing.

## The main result

Cords carrying `W:AB` or `W:MB`, out of cords that have side cords:

| | Balance (2) | Added (3) | Balance (4) | Added (5) |
|---|---:|---:|---:|---:|
| Paracas, 2 khipus | 0 of 37 | **30 of 31** | 0 of 29 | **0 of 8** |
| Santa, 4 khipus | 0 of 43 | **31 of 57** | 1 of 47 | **0 of 11** |

Cords whose sums and position disagree are left out, as are the two known exceptions, UR118 p5 and p70.

| Test, comparing cords with equal numbers of side cords | Paracas | Santa |
|---|---:|---:|
| Marks amounts added (3 and 5 both above 2 and 4) | p = 1.00 | p = 1.00 |
| Marks position 3 alone (above 2, 4 and 5) | p = 0.010 | p = 0.027 |

A planted sign that truly followed the role was found 92% of the time on Paracas and 99% on Santa, so the failure of the first test means something. A weak sign (60% against 20%) would have been missed.

## Other signs

| Sign among the side cords | Reading |
|---|---|
| A colour found on no other side cord in the row | Position only: third cord, p = 0.029 on Paracas and 0.028 on Santa |
| A mixed colour | Third cord on Paracas (p = 0.005), not on Santa (p = 0.99) |
| The main cord's own colour | No link |
| Two different colours | Cannot tell (needs two side cords) |

For balances the smallest p was 0.97. The cue in [santa-balances](../santa-balances/README.md), plain on 2 and mixed on 4, separates the two accounts rather than balances from amounts. Over whole khipus it holds on Santa (p = 0.0001, but it was found there) and not on Paracas (p = 0.53).

## How the sums were checked

**1. The account rules are real.** Exact matches from one row to the next, against 10,000 shuffles of each kind:

| | Matches | Rows shuffled | Only the amounts shuffled | p |
|---|---:|---:|---:|---:|
| Paracas, 2 khipus | 21 | 1.5 | 2.3 | 0.0001 |
| Santa, 6 khipus | 149 | 47.6 | 61.1 | 0.0001 |

The rule that makes the third cord an addition holds exactly only 5 times on Paracas (0.6 expected, p = 0.0004). UR088 and UR092 fail on their own and were not used for roles.

**2. No other khipu gave a usable test case.** The search covered 310 khipus with regular rows, without assuming which cord does what. It found UR089 again (p = 0.00015). No new khipu passed on "balance + amount". The best, UR045 (p = 0.008), has no side cords on its amounts. Several passed on "carried forward" alone, but those I checked were mostly equal numbers on neighbouring cords, or had hardly any side cords.

The search is weak. UR118 itself reaches only p = 0.009 on "balance + amount", so similar accounts could have been missed.

**3. Few cords have a clear role.** Of 870 cords on six khipus, 208 have one clear role and 662 are ties. The role differs from the position on 12. In simulations such calls are right only 25% to 59% of the time unless the margin is large. Three have a large margin (UR118 p71 and p72, UR091 p41), and none concerns the third cord.

**4. So the misplaced cords cannot decide it.** Power was 20% at best for the pair and its half (pair p = 0.24, half p = 0.11). This is why the main test uses the two "added" positions instead.

**5. Within the third position**, the first rule does not clearly fit better where the pair is present (19 of 29 rows, p = 0.32; half of the pair, p = 0.13). A strong link would have been found 81% of the time, a moderate one 36%.

## Follow-up after seeing the colours

These checks were not planned, so they count for less.

- **UR088**, left out above, agrees: 5 of 8 third cords, 0 of 19 others (p = 0.0007).
- **UR198, from Nazca**, has half of the pair on 8 of 15 third cords and 1 of 23 fourth cords (p = 0.0009). Its rows show no sign of this account: 8 matches, 6.9 expected. That favours a habit of layout over a bookkeeping role. It also has the colour on 2 of 6 sixth cords.
- **It is not universal.** AS044, QU014 and QU009 have rows of six and none of it on the third cord. AS006 has 2 of 5.
- **QU014 repeats a row of UR118** almost exactly (16, 105, 55, 239, 31, 52, with 15 for 105). There the third cord's side cord has the same code as those beside it. The numbers were shared and the colour contrast was not. This is one row, recorded by someone else.
- **In two rows of eight the pair is on the fourth cord**, as already known. So "third" describes rows of six, not a fixed count.

## What was already known

David Bonilla reported in November 2026 that side cords on the third cord have their own, whiter palette on Santa, Paracas and other six-cord khipus, including ones where he finds no running account (`COLOR_SECUNDARIAS.md`). He also found that the third cord's side cords never fit the sums. I read this after running the colour test.

New here, as far as I know: the comparison with the fifth cord, the planted signs, and the test within the third position.

## What changed along the way

All but the last were before any real colour was tested. Details are in [RULES.md](RULES.md).

1. A search for "carried forward" was added after the first search found nothing new.
2. A second way of assigning roles was added after the first left only 16 clear cords.
3. The test on misplaced cords was replaced. On shuffled colours it passed by mistake, because it reacted to which cords have side cords. False alarms were then at most 6%.
4. The follow-up block was added to the script after the colour run.

## Limits

- Two regional groups carry the main result. Khipus within a group are related.
- The fifth cord rarely has side cords: 8 usable cases on Paracas and 11 on Santa.
- Colour names depend on the recorder. In a separate check, the two catalogues agree on this sign for every cord in the rows of UR118, UR119 and UR087 to UR091. They share observations.
- Side cords on 2, 4 and 5 enter the sums and those on 3 do not. The colour could therefore mark a kind of side cord, not a kind of main cord.
- UR118 p82 and p83 look exchanged only if p75 is read as 12. With the [proposed 120](../paracas-fields/README.md) they fit in catalogue order.

## Best next step

Work out what the third cord does on **UR198**, first without colour. It has 29 rows and the same colour on the third cord, but not this account. If its third cord has another job, "amount added" is ruled out. If it is an addition of a different kind, the role reading is alive again.

*Done: [no job was found for it](../ur198-third-cord/README.md), so "amount added" is neither ruled out nor supported there.*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/account-roles/account_roles.py gate roles plant colour after
python studies/account-roles/account_roles.py search
```

The first line takes about two minutes and the search about two more. `FROZEN.sha256` was saved before the colour run. The script still matches it once the block between `# >>> Added` and `# <<<` is removed.

Sources: the [Paracas](../paracas-fields/README.md), [Santa balances](../santa-balances/README.md) and [Santa cohorts](../santa-cohorts/README.md) studies; David Bonilla, *La cuenta de la cuarta cuerda y las secundarias como salidas en khipus de Santa y Paracas*, v1.1, 24 November 2026 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)); [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), reports 08, 14, 24, 43 and 45.
