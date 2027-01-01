# Are jumps in knot height as deep as whole decimal places?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](places.py) · [Reproduce](#reproduce)

**No.** 41% of the deeper jumps lie near a whole number of places. That is what comes out if whole places mean nothing (39 to 40%). So a jump in knot height does not, in general, show that the maker left a decimal place free.

Whether the knots sit a little lower beside larger numbers stays open. There is no strong link.

The idea came from [UR1149](../total-rows/README.md), which stayed out of the test.

## Result

I searched every cord of every khipu for sudden jumps, and measured each in units of that khipu's own distance between decimal places. Jumps of less than half a place do not count.

| Test | Khipus | Jumps | Result | Without a link | p | Corrected for two tests |
|---|---:|---:|---:|---:|---:|---:|
| 1. Depth near a whole number of places | 67 | 96 | 41% | 50% or less | 0.95 | 1 |
| 2. Knots lower on the side with larger numbers | 37 | 50 | 60% | 50% | 0.11 | 0.22 |

"Near" means within a quarter place. With the spacing of other khipus, test 1 gives 40%.

How deep the 207 sudden jumps of 2 cm or more are:

| Places | under ¼ | ¼–½ | ½–¾ | ¾–1 | 1–1¼ | 1¼–1½ | 1½–1¾ | more |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Jumps | 13 | 98 | 50 | 26 | 13 | 5 | 2 | 0 |

Deeper jumps are steadily rarer. Nothing gathers around one place. Most jumps are not even half a place deep.

## How sure

**Test 1 is a real "no".** If a quarter of the jumps were whole places deep, a result this low would come up in only 2 or 3 of 100 trials. One jump in ten would still be possible (27 of 100).

**Test 2 says "cannot tell".** It would have found a strong link, with knots lower at 80% of the jumps, in 98 of 100 trials. It finds a weak one of 60% in only 24.

The result is the same without the five khipus whose shifts I had seen before (39%), on khipus with a clear cut in the earlier study (37%), and for the best cuts alone (38%).

## What this means

- The khipus were tied at changing heights, but by any amount. That fits a change of hand, of habit or of sitting better than a change in the size of the numbers. I have not tested which of these it was.
- **Correction on UR1149:** in [total-rows](../total-rows/README.md) I wrote that each jump there is about one decimal place deep. Measured in the same way as all others, its three jumps are 1.02, 0.76 and 0.71 places. Only one fits. That rows 10–16 leave the place for ten thousands empty is therefore only a possible reading.

## Limits

- The spacing between places varies on one khipu by about a fifth, which blurs the depths.
- The depth is a median of ten knotted cords on each side. Slow changes are not counted as jumps.
- Test 1 is cautious: it finds the effect in 67 of 100 trials if half of the jumps are whole places deep.

## Changed while building

Two earlier versions of test 1 found effects where nothing had been planted, and I replaced them before sealing. The estimate for "a quarter of the jumps" and the measurement of UR1149 came after the result.

## Best next step

Leave knot height. Use the one clear sign for totals instead: on AS156 [the totals hang on much longer cords](../total-rows/README.md). **Look for unusually long cords on all khipus and check whether their numbers are sums of other cords more often than the numbers on ordinary cords are.** Arithmetic can decide that, and every hit would be a passage that can be read. On average, [cord length is no general sign of totals](../total-rows/README.md#cord-length), so this would find single khipus like AS156, not a rule.

*Done: [no second khipu like AS156 was found](../long-cords/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/whole-places/places.py cuts
python studies/whole-places/places.py outline power test after
```

Each line takes under a minute and uses six processor cores. `FROZEN.sha256` seals the rules, the script and the cuts. `places.py` matches once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Source: cords in `data/maestro_cuerdas.csv`.
