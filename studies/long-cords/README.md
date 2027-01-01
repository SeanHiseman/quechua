# Do unusually long cords hold sums of other cords?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](long.py) · [Reproduce](#reproduce)

**No.** 12 of 447 unusually long cords hold an exact sum of cords near them. Chance gives 10. No khipu stands out on its own. So [AS156](../total-rows/README.md), which hangs its totals on much longer cords, is an exception in our data.

Sums do exist on ordinary cords, more often than chance. They sit at certain **places**: on the first cord of a group, or on a single cord beside one. Length does not mark them.

## Result

A cord is long if it is at least 1.25 times as long as usual on its khipu. Its number must be exactly the sum of the rest of its group, of the group beside it, or of a section near it that ends at a natural border.

| | Cords | Hold a sum | By chance |
|---|---:|---:|---:|
| **Long cords** | 447 | 12 (2.7%) | 10.0 |
| Ordinary cords of the same khipus | 6,581 | 160 (2.4%) | 103.2 |

| Test | Khipus | p |
|---|---:|---:|
| **Counted: long cords hit more often than others** | 136 | **0.95** |
| Without the 11 khipus with known rows of totals | 125 | 0.95 |

After correction none of the 136 khipus passes alone, and only one has p < 0.05 (7 expected at most).

## How sure

- **The search works.** On AS156 it proves 4 of 7 long cords, where chance gives 1.0, and none of its 54 ordinary cords. It also finds exact single sums named by Marcia and Robert Ascher on AS159, AS174 and UR1152.
- **The test would have seen a common habit.** If half of the long cords held sums on 10% of the khipus, it would have found that in 48 of 60 trials. At 5% of the khipus it finds it in 32.
- **A few single cases may be missed.** I count exact sums only. One broken cord or one wrong knot is enough to lose a sum.

## The few long cords that do hold sums

Three of the twelve are from Incahuasi. Each is the first cord of a group of three:

| Khipu | Long cord | The other two |
|---|---:|---|
| UR269 | 1,505 | 1,458 + 47 |
| UR256 | 603 | 593 + 10 |
| UR255 | 127 | 112 + 15 |

This is the known form of Incahuasi accounts: a total, a remainder and a fixed number. There it does not matter whether the cord is long.

## Where the sums are

I looked at this after the result. Ordinary cords only:

| Place of the cord | Sums | By chance |
|---|---:|---:|
| **First of its group** | 37 | 10.3 |
| **Single cord** | 26 | 5.0 |
| Last of its group | 13 | 10.8 |
| In between | 84 | 77.2 |

Both places are known from earlier work. First cords hold the totals at Incahuasi: the five khipus with the most sums (UR267B, UR255, UR269, UR275, UR256) all come from there. Single cords are often top cords, which are tied pointing upwards. So a reader could see a total by where and how the cord was attached.

**UR166** from Huando near Chancay shows it well. It has six top cords:

| Top cord | What it adds up |
|---:|---|
| 658 | the group before: 38 + 273 + 258 + 89 |
| 135 | the group before: 11 + ? + 60 + 16 (one cord is broken) |
| 612 | the group after: 38 + 169 + 319 + 86 |
| 805 | the group before: 56 + 250 + 365 + 134 |
| 1,417 | the two totals before it: 612 + 805 |
| 17 | the group after: 1 + 6 + 10 + 0 |

These totals, 1,417 among them, were already published by the [author of the data](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6). I did not find this in their reports: the group right after 1,417 (90, 636, 641, 150) adds up to 1,517. That is exactly one knot more, in the hundreds.

## Limits

- Length is known only for unbroken cords. Khipus with fewer than 20 measured cords are left out.
- The definition of a sum is fitted to AS156, which is not in the test.
- Top cords appear here as single cords. I did not test them apart.
- The luck comparison moves the long cords along the khipu together. Where few cords have numbers, few moves are possible.

## Changed while building

The first version allowed sums of any run of cords. It could not tell AS156 from chance, because running sums of small numbers pass through almost every value. I replaced it before any result.

## Best next step

**Test whether UR166 is an account that balances.** Its top cord of 1,417 adds up the two groups before it, and the group after it comes to the same number but for one knot. If that is no accident, the same amount stands there twice, made up in two different ways. Arithmetic can decide how often a top cord fits the cords on both sides of it, on UR166 and on all other khipus with top cords.

*Done: [perhaps on UR166, but not proven, and no other khipu confirms it](../ur166-balance/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/long-cords/long.py outline power
python studies/long-cords/long.py test after
```

The first line takes about a minute and a half, the second a few seconds. Both use six processor cores. `FROZEN.sha256` seals the rules and the script. `long.py` matches once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: cords in `data/maestro_cuerdas.csv`; find places in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/datos/quipus.csv`).
