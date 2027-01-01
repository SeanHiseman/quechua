# Are rows of totals tied differently?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](rows.py) · [Reproduce](#reproduce)

**There is no general sign for "total".** Rows that add up other rows are not marked by knot height, tying or knot direction. Cord length passes the test, but three khipus carry that result, and the totals hang on longer cords on some khipus and on shorter ones on others.

**One khipu marks its totals clearly: AS156.** Its eight cords of totals are 53 to 73 cm long. None of its entry cords is longer than 50.5 cm.

## Result

20 khipus have a row that adds up other rows, place by place. 17 of them were found by Marcia and Robert Ascher, three by my own search for exact sums. Each row is compared with the next six rows, only between cords of the same colour.

| Sign | Khipus | Rows of totals | Result | p | Corrected for two tests |
|---|---:|---:|---|---:|---:|
| Knot height, numbers with as many digits | 6 | 10 | average rank 51% | 0.27 | 0.27 |
| **Cord length** | 15 | 22 | average rank 62% | 0.0045 | **0.009** |
| Tying (not tested) | 6 | 7 | 0 differ from the rows beside them | | |
| Knot direction (not tested) | 12 | 22 | 0 differ from the rows beside them | | |

50% is what chance gives. The height test is small: it finds a shift of 4 cm in 79 of 100 trial runs, but one of 2 cm in only 48.

## Cord length

| Check | Khipus | p |
|---|---:|---:|
| All | 15 | 0.0045 |
| Without AS156 | 14 | 0.03 |
| Without the strongest three (AS156, UR1175, AS026B) | 12 | 0.14 |
| First rows on khipus without known totals (announced in the rules) | 156 | 0.55 |

- **Place does not explain it.** First rows in general do not stand apart.
- **Size does not explain it.** On ordinary rows, larger numbers hang on slightly shorter cords.
- **But there is no common rule.** Totals hang on longer cords on 8 khipus and on shorter ones on 7. On UR1175 the three rows of totals even differ among themselves. Cord length alone cannot tell a reader which row is a total.

## Totals often sit further down, probably to make room

If numbers of any length are compared, the knots on totals sit further from the main cord on 12 of 13 khipus. I had decided not to count this, because longer numbers are tied elsewhere on some khipus. A total often needs one more decimal place than its entries, and the other places then move down.

UR1149 shows how this works. It was left out of the test, because it raised the question.

| Rows | What they are | Ten thousands | Thousands | Hundreds | Tens |
|---|---|---:|---:|---:|---:|
| 1–2 | totals of rows 3–9 and 10–16 | 2 cm | 7.5 | 12.5 | 18.5 |
| 3 | total of rows 17–25 | | 3 | 8.5 | 13.5 |
| 4–9 | entries | | 3 | 9 | 14.5 |
| 10–16 | entries | | 7 | 13.5 | 19 |
| 17–25 | entries | | | 6.5 | 13 |

(Typical distance from the main cord.)

- The total in row 3 is tied like the entries right after it. It is not marked.
- The jumps come after row 9 and after row 16. They are 0.7 to 1 decimal place deep. *(Corrected on 1 January 2027: I had written "about one decimal place" for each.)*
- Rows 10–16 have no ten thousands, but they leave that place empty. So their places line up with their total in row 2. [In general, jumps do not follow decimal places](../whole-places/README.md).

**Correction:** in [knot-height](../knot-height/README.md) and [ascher-parts](../ascher-parts/README.md) I wrote that the break on UR1149 lies between the totals and the entries they add up. That was misleading. The break after cord 68 lies 13 rows after the totals, between two passages of entries. Both notes are corrected.

## Limits

- Few khipus have rows of totals, and the height test rests on six.
- The sums on AS050, AS074, UR1147, AS170 and UR1175 are inexact, as the Aschers say. Those on AS026B, UR149 and UR211 come from my own search and may be chance. Without these three, cord length gives p = 0.004 and height p = 0.09.
- **Mistake in the sealed rules:** they say that the sum on AS026B is in the Aschers' notes. It is not. The rules stay as sealed.
- I did not test colour. The Aschers describe it khipu by khipu.
- The checks without the strongest khipus, and everything on UR1149, came after the result.
- The data do not show why the totals of AS156 hang on longer cords.

## Changed while building

Before any result, I replaced two faulty power trials. I also found that rows of totals offer about twice as many values to compare, which would have made them look different for that reason alone. They are now thinned to the usual number.

## Best next step

Test whether **jumps in knot height are as deep as whole decimal places**. [81 khipus](../knot-height/README.md) have such a jump. If the depth fits one or two places more often than chance allows, a jump shows that the maker left room for larger numbers from there on. That would give these breaks a meaning, and it would show how large the numbers were expected to be.

*Done: [no, the depths do not follow whole places](../whole-places/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/total-rows/find.py
python studies/total-rows/rows.py outline power test after
```

It takes under a minute and uses six processor cores. `FROZEN.sha256` seals the rules and both scripts. `rows.py` matches once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: cords in `data/maestro_cuerdas.csv`; Ascher databook notes as copied in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/ds/n_databook/notas_ascher.csv`).
