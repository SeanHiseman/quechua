# Do knot heights change where the Aschers end a part?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](ends.py) · [Reproduce](#reproduce)

**Not in general. The blind test did not confirm it.** Knot height is no dependable way to find the parts of a khipu. Only when the break in height is very clear does it fall on a part end more often than luck: 6 of 14 khipus against 1.5. I saw that split after the result.

The question came from [knot-height](../knot-height/README.md), where a break in height matched a part of Marcia and Robert Ascher exactly on UR1149 and UR1109.

## How it was kept blind

I calculated the height cuts of 84 khipus and sealed them without looking. Then I read the Aschers' notes next to the group sizes and wrote down where their parts end. Only after sealing that list as well did I compare the two.

## Result

| Test | Khipus | Found | Luck | p | Corrected for two tests |
|---|---:|---:|---:|---:|---:|
| 1. Are height changes larger at part ends than at other borders? | 16 | average rank 50% | about 50% | 0.22 | 0.22 |
| 2. Do the sealed cuts hit a part end (within two cords)? | 12 | 4 hits | 1.5 | 0.0495 | 0.099 |

Neither passes. Test 1 would have found a shift of 2 cm in every second part in 59 of 60 trial runs, but a shift of 1 cm in only 16. So most parts described by the Aschers were not tied at clearly different heights.

With colours mixed, test 1 gives p = 0.028. That was not to count, because the Aschers used colour to set some parts, and height depends on colour. It also fades without the strongest three khipus (p = 0.20).

## Clear breaks only

After the result I counted all khipus with described parts, including the eleven whose cuts I had seen before. A cut is "clear" if it has p < 0.05 by itself.

| Cuts | Khipus | Hits | Luck | p |
|---|---:|---:|---:|---:|
| Clear | 14 | 6 | 1.5 | 0.001 |
| Clear, without UR1109 and UR1149, which raised the question | 12 | 4 | 1.3 | 0.03 |
| Unclear | 9 | 2 | 1.3 | 0.38 |

| Khipu with a clear cut | Cut after cord | Parts end after | |
|---|---:|---|---|
| UR1109 | 203 | 48, 103, 153, 203, 228, 261 | exact |
| UR1149 | 68 | 10, 68 | exact |
| AS207A | 77 | 1, 77, 149 | exact |
| UR1145 | 30 | 2, 30 | exact, blind |
| UR1113 | 47 | 44, 105, 161 | two cords after the marker, blind |
| AS044 | 44 | 42, 57 | two cords off |
| UR1152 | 35 | 9, 24, 44, 56 | miss |
| UR1088 | 43 | 2, 51, 82 | miss |
| UR1144 | 24 | 16, 37, 58 | miss |
| UR1136 | 100 | 90 | miss by one row |
| UR1175 | 130 | 104, 119 | miss |
| UR1126 | 38 | 65, 97 | miss |
| AS050 | 241 | 59, 186 | miss |
| UR1084 | 271 | 186 | miss |

This is a fair count of all clear cuts, but it is not blind. Read it as a hint: a clear break in height sits on a part end about four times in ten, not always.

## What this means

- **Two kinds of division.** The Aschers' parts follow spacing, markers and colour, which a reader sees. Breaks in height show how the khipu was made. Now and then the maker stopped at the end of a part, and often in the middle of one.
- On UR1126, AS050 and UR1084 the break lies deep inside a part. As the Aschers describe it, the layout runs on across it. So a khipu could be continued in another way of tying without its plan changing.
- On UR1145 the two parts also use different kinds of knots, so the height may simply follow from that.

## Limits

- The blind test had to do without the clearest cuts, because most of them were known already. That makes test 2 weak.
- A khipu with several parts gets only one cut.
- I read the part ends from a scanned copy of the notes and matched them to our groups. On twelve khipus a marker cord stands between two parts. It belongs to neither, and a cut on either side of it counts.
- The Aschers' parts are a description by modern readers. They are not proof of how the makers divided the khipu.

## Best next step

Ask whether **totals were tied differently from the entries they add up**. On UR1149 the break lies between a passage that opens with a row of totals and the nine rows which that row adds up. The Aschers name rows of totals on several khipus. If their knots sit at another height than the knots of the entries in the same column, that would be a visible sign for "total". Numbers with as many digits must be compared, because totals are larger. UR1149 would stay out.

*Done: [there is no general sign for totals; AS156 hangs them on longer cords](../total-rows/README.md). The row of totals on UR1149 is tied like the entries right after it.*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ascher-parts/cuts.py
python studies/ascher-parts/ends.py outline power test after
```

It takes about a minute and uses six processor cores. `FROZEN-CUTS.sha256` seals the cuts, `FROZEN.sha256` the rules and the script with the part ends. The script matches once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: knots in `data/maestro_cuerdas.csv`; Ascher databook notes as copied in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/ds/n_databook/notas_ascher.csv`).
