# Rules: are rows of totals tied differently?

Written 1 January 2027 by Claude Code, before any height or cord length on a row of totals in this list was compared.

On some khipus one row adds up several other rows, place by place. Did the maker mark such a row in the cord itself, by knot height, cord length, tying or knot direction?

## Khipus

- 20 khipus with rows of totals, listed in `rows.py` (`TOTALS`). 18 come from the notes of Marcia and Robert Ascher. Some of their sums are inexact, and they say so (AS050, AS074, UR1147, AS170, UR1175).
- UR149 and UR211 come from our own search for exact sums (`find.py`). It finds 7 rows on 6 khipus, where 3 are expected by chance, so these two may be chance. Of the other four, AS026B and UR1120 are in the Aschers' notes. AS066 and JC001 are left out, because their sums are the weakest.
- Left out: **UR1149**, which raised the question. Also khipus where only single cords are totals or the sums do not go place by place (UR1096 stays, with four places of six), and UR1049 and AS178, where too little is certain.

## Two counted tests

1. **Knot height.** Each row is compared with the next six rows towards the entries, only between cords of one colour, numbers with as many digits, and the same decimal place. Measure: rank-sum z without sign.
2. **Cord length.** The same, between unbroken cords of one colour.

Do rows of totals stand apart from their neighbours more than the other rows of the same khipu do? Luck: the rows of totals are dealt out anew among all rows of the khipu, 4,000 times. All khipus are added up, each on its own scale.

**Pass:** p < 0.05 after Holm correction for two tests.

If a test passes, I check whether first rows also stand apart on khipus without known totals. On most khipus the totals come first, so place could explain the result.

## Shown but not counted

- Height with any number of digits: more khipus, but numbers with more digits are tied elsewhere on some khipus (on ordinary rows by 2 to 8 cm on UR1143, AS199 and AS207A).
- Tying and knot direction: a count of rows that differ from the rows beside them. Too few khipus vary for a test.

## Power

Ordinary rows drawn at random play the rows of totals and get shifted. 100 runs each.

| | no shift | found |
|---|---|---|
| Height (6 khipus, 10 rows of totals) | 1 | 2 cm: 48, 4 cm: 79, 6 cm: 88 |
| Length (15 khipus, 22 rows of totals) | 1 | 5 cm: 79, 10 cm: 100 |

If nothing is found, a shift of 2 cm in height stays possible.

## Changed while building, before any result

- The first two power trials were wrong (one too kind, one finding shifts where there were none) and were replaced.
- Rows of totals have about twice as many values to compare as other rows. That alone would make z larger, so they are thinned to the usual number for their khipu.

## Already seen

- The best height cuts of AS050, AS170, AS207A, UR1088, UR1143, UR1152, UR1175 and UR1176. None falls at the edge of a row of totals.
- Height shifts between numbers of different length, on ordinary rows of nine of these khipus.
