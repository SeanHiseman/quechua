# Do whole columns of a list add up to full tens?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](columns.py) · [Reproduce](#reproduce)

**Not in general.** On [UR199](../shared-blocks/README.md) seven of nine columns add up to a full ten. On 114 other khipus the share is exactly what luck gives.

| | Columns that add up to a full ten |
|---|---:|
| Found | 54 of 526 |
| Luck (numbers exchanged within each row) | 52.2 |

p = 0.39. No khipu passes alone. The test was fixed beforehand and is strong: had one khipu in twenty done this, it would have been seen in 22 of 30 trial runs, and one in ten in 29 of 30.

## What this means

Most lists on khipus were not made by dividing round totals over their rows. Where it does happen, it marks a special kind of record. The clear cases so far:

| Khipu | From | What is shared | Shares |
|---|---|---|---|
| AS156 (the Aschers) | Pachacamac | 360 and others | 7 |
| UR199 | Pachacamac | 220, 110, 50, 30, 20 | 7 |
| UR190 | Huaca Pérez, Lima | 100, 140, 70 | 3 |
| UR1161, or AS161 (the Aschers) | Ica | 100 | 6 |
| AS066 (the Aschers) | unknown | 50 | 8 |

HP037, from Huacho, is built from thirds of 400 but not as a list. Four of these six are from the coast around Lima. That is an impression from a few khipus, and many of the khipus in the data come from there.

## Limits

- Only lists of four or more neighbouring groups of one size, and only columns without a broken cord.
- Totals that are not full tens would not be seen.
- By my rule for lists, UR199 itself would be seen only in part, because two of its rows lack a cord.

## Best next step

Test the **steps of 11** on UR199: 11, 22, 33, 44 in the white column, in both halves. HP055 and its copy UR1084 also have many 22s, 33s, 66s and 222s, and UR1141 has mostly 22s. Eleven is ten and one more, so these cords may show a fixed addition of one for every ten. The test is simple: count numbers whose tens and units digits are equal on all other khipus, against the same digits paired at random. The four khipus named here would stay out.

*Done: [no sign of it on any other khipu](../elevens/README.md).*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. Before, it was 50 of 500 columns on 106 khipus against 49.4 (p = 0.46). No conclusion changes.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/shared-columns/columns.py outline power test
```

It takes about half a minute and uses six processor cores. `FROZEN.sha256` was saved before the test, and the script has not changed since.

Sources: cord tables in `data/maestro_cuerdas.csv`; Ascher databook notes for AS066, AS156 and AS161, see [even-shares](../even-shares/README.md).
