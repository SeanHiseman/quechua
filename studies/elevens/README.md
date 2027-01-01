# Is one added for every ten?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](elevens.py) · [Reproduce](#reproduce)

**No sign of it.** The white column of [UR199](../shared-blocks/README.md) goes 11, 22, 33, 44. I asked whether this is a khipu habit of adding one for every ten. On 640 other khipus nothing points to it.

| What such a habit would leave | Found | Luck | p |
|---|---:|---:|---:|
| Numbers with equal digits, 22 to 99 | 367 of 3,166 | 381.2 | 0.81 |
| Multiples of 11 from 100 up | 394 of 4,223 | 383.9 | 0.30 |
| A tenth on the next cord (30 beside 3) | 125 of 15,058 | 194.9 | 1.00 |
| A tenth on a side cord | 128 of 6,984 | 124.1 | 0.35 |

No single khipu passes after correction. The numbers beside 22, 33 and 44 are as common as they are: 21, 22 and 23 occur on 117, 121 and 121 khipus.

I also searched 301 places in repeated rows for a column that goes up in steps of 11. **There is none.** Among the khipus left out, only UR199 and UR1084 have one, and UR1084 has just 22 and 33 (with one 32).

## What this means

The steps of 11 on UR199 are its own. They may be a unit used on that khipu or a coincidence of a few repeated shares. They say nothing about khipus in general, and "one for every ten" should not be used as a reading.

The third count is well below luck for a plain reason: neighbouring cords hold numbers of similar size, so a tenth is rarely next door.

## How far the "no" reaches

- If one khipu in ten had the habit, in one number or pair in eight, tests 1 and 3 would have found it in 23 of 24 trial runs. At one in twenty, test 1 finds nothing and test 3 finds it in 6 of 24. I did not measure the power of test 2.
- A tenth paid out of several cords together would not be seen.
- Report 01 of *What the khipus add up to* had already looked for tenths on side cords and between groups, and found none. The fourth count confirms it.

## Best next step

Look at **sevens**. UR199 shares its totals over seven rows and AS156 over seven pairs. Both are from Pachacamac, and [MM001](../mm001-form/README.md) is a form filled in seven times. Three cases prove nothing, but the question is easy to test: are lists of seven entries more common than lists of six or eight, and more so at Pachacamac than elsewhere? Those three khipus would stay out.

*Done: [seven is not special](../sevens/README.md).*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. The third row was 122 of 14,584 against 193.8. No conclusion changes.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/elevens/elevens.py outline known power test
```

It takes about half a minute and uses six processor cores. `FROZEN.sha256` was saved before the test, and the script has not changed since.

Sources: cord tables in `data/maestro_cuerdas.csv`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 01.
