# Does a cord's colour say anything about its own number?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](numbers.py) · [Reproduce](#reproduce)

**Dark brown does not mean "nothing here". Dark brown cords look empty because they break.** Two earlier analyses linked dark brown (KB) with cords that have no knots. The link is strong when every cord is counted and disappears among cords whose end is intact.

- **Dark brown:** damage, not a sign. This holds for side cords and for main pendants.
- **White with light or medium brown (`W:AB`, `W:MB`):** no link with being blank or with the size of the number. A strong habit is excluded, a mild one is not.
- **White main pendants** carry larger numbers than their neighbours. It is the only one of 24 colours to pass, and it was already known.

## Dark brown

Each cord is compared only with its neighbours: side cords on the same parent, or pendants in the same group. The figure is the extra share of dark brown cords without knots.

| | Every cord | Intact end | Broken end |
|---|---:|---:|---:|
| Side cords | +0.31 (p = 0.0002) | **−0.05** (p = 0.03) | +0.25 (p = 0.002) |
| Main pendants | +0.26 (p = 0.0002) | **+0.01** (p = 0.75) | +0.22 (p = 0.0002) |

The p-values give each khipu one vote. The intact tests use 38 khipus for side cords and 67 for pendants. A habit on 30% of cords would have been found more than 99 times in 100. The small negative value does not pass the fixed threshold of 0.025.

**Why they look empty** (follow-up, not planned). KB cords are recorded as broken in 51% of cases, against 17% for all cords. They break close to where they are tied on, before the knots begin.

| Broken side cords | Dark brown | Other colours |
|---|---:|---:|
| Middle length of what is left | **2 cm** | 10 cm |
| Blank, 0 to 5 cm left | 96% | 91% |
| Blank, 5 to 10 cm left | 56% | 61% |
| Blank, 10 to 20 cm left | 32% | 34% |
| Blank, 20 to 40 cm left | 20% | 22% |

At equal length they are no emptier than other broken cords.

**Some of the lost pieces survive.** The catalogue notes for AS209 describe loose dark brown fragments that carry knots: a long knot of 4, a long knot of 9 and a cluster of 3. The cataloguer matched them to stubs such as p31s1 and p54s1, which the data give as empty.

## What this corrects

- **Report 02 of *What the khipus add up to*** lists "dark brown = cord without knots" among its three shared colour effects. The authors warned that damage was unchecked.
- **Bonilla's reserved colour for a side cord without knots.** On Paracas (UR118, UR119), 39 of the 41 dark brown side cords are blank with a broken end, and 40 of 41 are at most 5.5 cm long. On Santa the blank white side cords on UR089, UR090 and UR091 have lost their ends too: 17 broken, 1 unfinished.
- **A warning for every study here.** The master table enters 5,480 broken cords without knots as 0. They are unknown, not zero.

The rules and the test did not change after the results. The broken-cord table and the Paracas count were added afterwards. The [next study](../lost-side-cords/README.md) checks this against the running accounts.

## White with brown

This is the sign on the third cord of the six-cord rows. On 46 khipus it is no more or less often blank than its neighbours (intact ends, p = 0.78). On 43 khipus its number ranks no higher or lower (p = 0.71). Counting broken cords, it had looked less often blank (p = 0.008), which is the same trap in reverse. The test for size is weak: it finds a habit on 60% of cords 89 times in 100, but on 30% only about 20.

## White main pendants

With intact ends, white pendants outrank their neighbours on 171 khipus and fall below them on 100 (p = 0.0002). The lean is small. Report 02 found the same with every cord, so this adds only that damage does not explain it. No side-cord colour passes.

## Limits

- "Intact" means the catalogue records a knotted end. Mistakes in that column would blur the result, not create it.
- Colour names depend on the recorder. Comparing neighbours on one khipu reduces this.
- Real blank cords exist: 56 of 362 intact dark brown side cords have no knots, much like other colours (20%).
- UR118 and UR119 were left out of the dark brown test, and UR198 out of the white-and-brown one, because their answers had been seen.

## Best next step

White is the only colour tied to size across many khipus. Find out why, using intact cords and leaving out first cords and known sums, which are often white.

*Done: [it follows the place, not the colour](../white-cords/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/side-cord-numbers/numbers.py count power test after
```

It takes about two minutes, most of it `power`, and uses the list of copied khipus from [account-roles](../account-roles/README.md). `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 02; David Bonilla's package of 24 November 2026, `COLOR_SECUNDARIAS.md` ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)); [Contreras](https://arxiv.org/abs/2612.08613) on dark colour and damage in main pendants, as cited in [berlin-side-cords](../berlin-side-cords/README.md).
