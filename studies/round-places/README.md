# Do some places hold round numbers and others exact ones?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](places.py) · [Reproduce](#reproduce)

**Not shown as a general habit.** On [MM001](../mm001-form/README.md) some places hold full tens and others exact numbers. I tested the same idea on other khipus, with the rules set in advance. The colour of a cord does not tell whether its number is round. Its position narrowly fails the test, so that question stays open.

**An exact number does not have to be a count, either.** AS156 shows why: its exact numbers come from sharing out a round total.

## The test

Only main cords with an intact end count, because a break takes the units away. Numbers are compared only with others of similar size on the same khipu.

| A place is | Khipus | p, all together | Alone at p < 0.05 | Luck alone |
|---|---:|---:|---:|---:|
| The position in a repeated colour pattern | 11 | 0.34 | 1 | 0.6 |
| The position in groups of one size | 38 | 0.018 | 5 | 1.9 |
| A colour | 35 | 0.40 | 2 | 1.8 |

The second row does not pass: corrected for three tests, 0.018 becomes 0.055. It also depends on four khipus from Incahuasi (UR268, UR269, UR270 and UR278). Without them p is 0.10. Khipus from there take fixed amounts off at set places, which could be the reason.

No single khipu passes after correction. First cords are not generally exact: p = 0.049 in the first row, but 0.24 in the second, and the rules asked for both.

**How far the "no" reaches.** If a quarter of the khipus had the habit, the second row would have shown it in 55 of 60 trial runs. At one in ten, only in 22 of 60. So the habit could exist on a few khipus. The other two rows are weaker.

## MM001 under these stricter rules

| Accounts | Numbers | p |
|---|---:|---:|
| 2, 3 and 4 | 47 | 0.014 |
| 2 and 3 only | 30 | 0.003 |

The pattern on MM001 stands, but it was found by looking. It is weaker than I first reported, because some cords had lost their ends.

## Round and exact sections, and AS156

After the result I asked whether round numbers gather in one half of a khipu instead. They seem to (95 khipus, p = 0.0005). Without the three strongest khipus the signal is weaker but still there (p = 0.012). Only AS156 passes alone.

AS156, from Pachacamac, is the clearest case. **Marcia and Robert Ascher worked it out in their databook**, and the record here agrees:

| Section | Cord 1 of each pair | Cord 2 of each pair | Totals at the start |
|---|---|---|---|
| Before the marker, mottled and white | 20, 20, 20, 40, 20, 20, 20 | 50, 40, broken, 60, 50, 50, 50 | 160 and 350 |
| Before the marker, brown | 20, 20, 20, 40, 20, 20, 20 | 50, 40, 50, 60, 50, 40, 40 | 160 and 330 |
| After the marker, mottled and white | 20 seven times | 52, 52, 52, broken, broken, 50, 50 | 140 and 360 |
| After the marker, brown | 20 seven times | 51, 51, 51, 52, 51, 52, 52 | 140 and 360 |

Six of the eight totals are exact. The other two work if the broken cords held 50, and 104 between them.

Each side of the marker adds up to 1,000. The Aschers noted that 1,000 does not divide evenly by 7 or 14, so whole numbers close to each other are the best possible. The last row shows it best: 360 in seven parts is four 51s and three 52s, exactly what the cords say. They saw the same on AS161 (100 in six parts) and AS066 (50 in eight parts).

So before the marker the shares are full tens and uneven; after it they are as even as whole numbers allow. **The exact numbers there are a result of dividing, not of counting.**

## Limits

- The three tests need groups of one size or several colours in one group, and ten numbers that can be compared. Most khipus do not have that.
- An intact end does not prove that no knots are missing.
- Report 11 of *What the khipus add up to* already showed that whole khipus differ in how round they are, and warned about broken cords.
- The section test and the MM001 check were added after the first results. A check of neighbouring cords also gave a low p (0.009), but it comes from HP055, which repeats the same constant columns.

## Best next step

Look for even shares on every khipu. The sign is simple: neighbouring cords that differ by at most 1 and are not all equal, with a sum that is a full ten or a total recorded elsewhere on the khipu. By luck about one sum in ten is a full ten. AS156, AS161 and AS066 set the rule and stay out of the count. Each hit would show an operation, "share this out equally", without translating anything.

*Done: [the habit is probably wider, and UR190 and HP037 show it clearly](../even-shares/README.md).*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. **This changes the answer on position.** Before, it was 34 khipus with p = 0.10, and I wrote that position does not tell whether a number is round. The split into halves had p = 0.054 without its three strongest khipus, and I wrote that the signal fades.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/round-places/places.py outline power test after
```

It takes about a minute, most of it `power`, and uses six processor cores. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: [mm001-form](../mm001-form/README.md); Ascher databook notes for AS066, AS156 and AS161, as copied in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/ds/n_databook/notas_ascher.csv`), and its report 11.
