# Does a change of knot direction mark a new part?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](direction.py) · [Reproduce](#reproduce)

**Partly. Where the knot direction changes, the cord colours tend to change too, but only slightly more than elsewhere.** The change goes with content, yet it is too weak a sign to divide a khipu by. The opening of the khipu does not come back after it.

The question came from [HP037](../hp037-reading/README.md), where every knot is tied S up to cord 17 and Z from cord 18 on. HP037 stayed out of the test.

## Four signs of a new part

I compared places where the direction changes with other places on the same khipu. Places between groups were compared only with places between groups, and places inside groups with places inside groups.

| At a change, is there | Khipus | Changes | p | Corrected for four tests |
|---|---:|---:|---:|---:|
| a wider gap on the main cord? | 5 | 11 | 0.21 | 0.42 |
| **a change of colours?** | 28 | 52 | **0.0055** | **0.022** |
| the opening of the khipu again? | 28 | 56 | 0.71 | 0.71 |
| a shift in knot height? | 26 | 52 | 0.021 | 0.062 |

- **Colours pass.** The rules set beforehand read this as "the change marks a part".
- **Knot height just misses.** If it is real, it points to another way of working, such as a second hand or a second sitting.
- **The opening does not return.** If half the khipus had this, the test would have found it in 38 of 60 trial runs.
- **The gap cannot be judged.** Only five khipus have usable gaps.

No single khipu passes alone after correction.

## How strong is it?

Weak. Of the 52 changes, 33 have a colour difference in the upper half for their khipu (63%, against 52% of all places).

Checks added after the result:

| Colours, with | Khipus | p |
|---|---:|---:|
| three cords on each side instead of five | 28 | 0.021 |
| eight cords on each side | 28 | 0.024 |
| no khipus without decimal numbers | 26 | 0.007 |
| only places between groups | 15 | 0.066 |
| only places inside groups | 15 | 0.008 |
| the three strongest khipus left out | 25 | 0.071 |

The effect does not depend on the number of cords I compare, and a few khipus do not carry it alone. But it fades without the strongest three.

## Another explanation

Direction may follow the **colour of the single cord** and not a part of the khipu. On 19 khipus, cords of one colour keep one direction slightly more often than their place explains: 1,327 cords against 1,315.8 by luck (p = 0.006). Someone who ties all white cords first and all brown ones later could leave such a trace. The test cannot separate this from "a new part".

## What this means for HP037

Its two parts differ far more than those of any typical khipu here. The knots also sit at other heights, with no overlap at any decimal place:

| Decimal place | Cords 1–17 | Cords 18–26 |
|---|---:|---:|
| Hundreds | 2.5–4.0 cm | 5.5–7.0 cm |
| Tens | 6.5–8.5 cm | 9.5–10.5 cm |
| Units | 9.5–11.5 cm | 16.5–17.5 cm |

This is not just a ruler held at another starting point: the units moved about 6 cm, the others about 3. So HP037 really was made in two ways, and that also makes a slip of the recorder unlikely. It is a special case and not an example of a general rule.

## Limits

- Only 28 khipus change direction in blocks of three cords or more. Most khipus use one direction throughout.
- Direction was recorded by different people, and for many khipus not at all.
- Reports 03 and 06 of *What the khipus add up to* had already shown that direction stays the same within groups and runs in blocks. New here is the comparison with colours and heights at the changes.
- I rebuilt the script twice before sealing the rules, because the first versions kept too few khipus. I saw counts and power then, but no results.

## Best next step

Use **knot height** instead of direction. Nearly every khipu has it recorded, not just 28. On HP037 it marks the break as clearly as direction does. The test: find places where the knots of all decimal places jump to another height together, and ask the same questions there (colours, gap, opening). That could find khipus made in two parts that nobody has noticed. HP037 would stay out.

*Done: [many khipus have two stretches, and two breaks match the Aschers' parts](../knot-height/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/knot-direction/direction.py outline power test after
```

It takes about half a minute and uses six processor cores. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: knots in `data/maestro_cuerdas.csv`; gaps in `data/khipu.db`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), reports 03 and 06.
