# Which features of a cord go with its amount when it is knotted again?

Exploratory research note · 2 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Runs](pairs.py) · [Test](travel.py) · [Output](test.txt) · [Rival explanations](ADDENDUM.md)

**Nothing is established.** Side cords first appeared to go with the repeated amount. The numbers reproduce, but the result does not pass the further tests fixed in [the addendum](ADDENDUM.md). Colour is unsettled. Ply, attachment and knot direction cannot be told. Nobody has reviewed this.

## The first result

Runs of equal amounts were found from the numbers alone: 32 runs, 227 aligned cords, 14 families of khipus (khipus joined by a run, and repeats within one khipu). A feature had to beat two controls: the same run with one side rotated, and other cords at the same place in their group.

| Feature | Above the rotated run | Above same place | Verdict under the rules | Chance of passing if half the cords copied it |
|---|---|---|---|---:|
| Having side cords | +0.26, p < 0.001 | +0.30, p < 0.001 | Passed (then see below) | 50% (second program 49%) |
| Colour | +0.34, p < 0.001 | +0.10, p = 0.07 | Depends on the weighting | 100% |
| Knot direction | +0.15, p = 0.04 | +0.18, p = 0.009 | Cannot tell | 0% |
| Attachment | +0.15, p = 0.31 | 0.00, p = 0.53 | Cannot tell | 0% |
| Ply | no variation | +0.09, p = 0.28 | Cannot tell | 0% |

**These excesses are not shares of all cords.** `travel.py` averages only over runs or cords for which the control could go either way, then gives each such family the same weight. For side cords that is 4 of 14 families in the rotation control. Over all aligned cords the excess is +0.07 and +0.09.

## Rules that were only in the scripts

RULES.md refers to `pairs.py` for the runs. A [second program](check.py), written from the text before the scripts were opened, found 60 runs (483 cords, 28 families). With the following choices added it finds the same 32 runs, 227 cords and 14 families ([output](check_script_rules.txt)):

- Input is `maestro_cuerdas.csv`; khipus are named by `kfg_id`. A broken cord (termination B or R) has no amount.
- A run is a contiguous stretch of pendants, read either way. Its score is the sum of log2(1 / corpus share) over its non-zero amounts, counting an immediate repeat once. The floor is 30. A cord is matched at most once with each other khipu.
- The excess is averaged only where the control can go either way. The rotation control drops a run if some rotation leaves no known pair.
- Colour codes are compared without bracketed positions. Main knot direction is the commoner of S and Z, none in a tie.
- "Compared before" includes UR1131, MM008, MM015 and MM016.

With these, side cords and the same-place colour figure agree (+0.26, +0.30, colour p = 0.068), as do the attachment figures. Knot direction under rotation differs (+0.21 against +0.15) because unknown values are handled differently; it is "cannot tell" either way.

**Colour depends on the weighting.** Averaged over all aligned cords, which the text of the rules also allows, colour passes every condition (same place +0.06, p = 0.001; worst leave-one-family-out p = 0.03). RULES.md did not choose between the two, so colour is neither shown nor ruled out.

The place control was corrected after the first power run and before the real comparison, as [RULES.md](RULES.md) says. The correction is right: the matched cord has to be one of the candidates. The frozen checksum covers only the corrected version.

## Rival explanations

Written down and checksummed before they were run ([ADDENDUM.md](ADDENDUM.md)), on the side-cord feature, over all cords. Run on both sets of runs: [32 runs](rivals_script_rules.txt) and [60 runs](rivals_own_rules.txt).

| Rival | Outcome |
|---|---|
| Size of the amount | Survives a similar-amount control. Fails with similar amount **and** same place when the first khipu is the pool (+0.01, p = 0.28; 60 runs p = 0.39). |
| Fixed place | Survives (group of the same size; place counted from the end). With the first khipu as pool one figure is p = 0.035 on 32 runs. |
| Sums and balances | Survives. Few runs are tied to an account structure (2 of 32). |
| Recording | No run has identical knot positions on both sides. Pairs from different recording series are too few to tell. Who knotted them cannot be tested. |
| Copied as a unit | Cannot be separated. Every run is a copied stretch, so this design cannot tell a label from a part of a stretch copied whole. Runs between khipus show it; within one khipu it is weak. |
| A few families | **Fails.** On 32 runs only 4 families vary under rotation and 6 by place; sign test p = 0.06 and 0.11. On 60 runs the sign tests pass (p = 0.004, 0.04) but leaving out one family gives p = 0.018, above the 0.01 set. Leaving out any two stays below 0.05 in both. |

The addendum said the claim fails if the last test fails, so it does. One part of that test was badly designed: with 4 varying families a sign test cannot reach 0.05. The by-place sign test could have passed and did not.

What remains is a lead: where one copy of an entry has a side cord, the other has one more often than chance, on a few families. Of 227 aligned cords both have side cords on 19 and only one has on 25. Of the 19, 8 carry the same side numbers.

## Limits

- That copies share side cords is visible in earlier descriptions of single pairs. I could not read Urton's 2005 paper on duplicate khipus, so nothing here is claimed as new.
- The runs and most families were already known as copies.
- Five records that are one object measured twice were left out (equal cord lengths).
- The p-values draw each cord independently. Side cords cluster within a khipu, so they are too small; the family tests are the safer guide.
- The 60-run set includes broken amounts and about 4 runs expected by chance.
- The second program was written by the same kind of system as the first. That is not outside review.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
cd studies/travels-with-amount
python travel.py test          # first program
python check.py script         # second program, same choices
python check.py script power
python check.py                # second program, own choices (several minutes)
python rivals.py script
python rivals.py               # several minutes
```
