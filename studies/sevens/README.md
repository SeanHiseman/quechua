# Are lists of seven special?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](sevens.py) · [Reproduce](#reproduce)

**No.** [UR199](../shared-blocks/README.md), AS156 and [MM001](../mm001-form/README.md) all have seven entries in a list, but that looks like coincidence. On 650 other khipus seven is not favoured, and Pachacamac is no exception.

## Seven against its neighbours

Number of khipus with at least one list of each length:

| What is counted | 5 | 6 | **7** | 8 | 9 | Seven against six and eight | p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rows of one size | 26 | 21 | **19** | 17 | 16 | 1.01 times | 0.47 |
| Rows of one size and colours | 13 | 12 | **11** | 12 | 6 | 0.92 | 0.57 |
| Cords in a group | 191 | 188 | **131** | 139 | 90 | 0.81 | 1.00 |
| Cords of one colour | 97 | 73 | **52** | 36 | 32 | 1.01 | 0.44 |

Groups of seven cords are rarer than groups of six or eight. That fits a liking for even numbers: groups of 10 and 12 cords are also more common than groups of 9 and 11 (101 and 71 khipus against 90 and 50).

## Pachacamac against the rest

Khipus that have a seven, among those with a list of 5 to 9:

| What is counted | Pachacamac | Elsewhere | p |
|---|---:|---:|---:|
| Rows of one size | 3 of 11 | 16 of 70 | 0.50 |
| Rows of one size and colours | 2 of 6 | 9 of 39 | 0.46 |
| Cords in a group | 15 of 55 | 116 of 362 | 0.81 |
| Cords of one colour | 5 of 15 | 47 of 153 | 0.52 |

## How far the "no" reaches

- **Cords: firm.** If one khipu in five with a six, seven or eight had been made into a seven, the test would have seen it in 59 of 60 trial runs for cords in a group, and in 44 of 60 for cords of one colour.
- **Rows: cannot tell.** When I measured the power, 41 khipus had a list of six, seven or eight rows. Even with one in three turned into sevens the test finds it about half the time. Still, there is no hint of an effect.
- Lists are cut where the size or colour of the rows changes. A list marked off in another way, as on MM001, would be missed.

## What this means

The number of entries on UR199, AS156 and MM001 should be read as belonging to each khipu. It is not a sign of a shared scheme of seven.

## Best next step

Read **HP037** from end to end. It has only 26 main cords, and nearly all of its uneven numbers are thirds of 400, 800, 2,000 or 4,000 ([even-shares](../even-shares/README.md)). On such a small khipu every cord can be tried: which thirds belong together, whether their colours say so, and how the 500s and 40s fit in. Shuffled colours and places give the comparison.

*Done: [four round numbers with a third added, perhaps in two parts](../hp037-reading/README.md).*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. The tables show the new numbers. Seven against six and eight was 1.06, 0.88, 0.80 and 1.00 times before (p 0.39, 0.61, 1.00, 0.49). No conclusion changes.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/sevens/sevens.py outline power test
```

It takes about ten seconds. `FROZEN.sha256` was saved before the test, and the script has not changed since.

Sources: cord table in `data/maestro_cuerdas.csv`; find places in `data/khipu.db`.
