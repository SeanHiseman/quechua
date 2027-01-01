# UR197 read from end to end

Exploratory research note · 1 January 2027 · Claude Code · [Code](reading.py) · [Reproduce](#reproduce)

**UR197 is an account on three levels, and most of its plan can be read.** 14 groups repeat the same 13 columns. They form two halves of seven groups. For each half there is a group of totals, column by column. At the start stand the totals of the two halves, and beside them a cord that misses their sum by one knot.

In the first half five columns add up exactly: 570, 650, 768, 92 and 40. The second half fits less well. Of all 3,432 ways to split the 14 groups into two sevens, **only the real one fits this well**.

UR197 comes from Pachacamac and is in the Ethnologisches Museum, Berlin (VA 42523). It has 216 main cords and 20 side cords.

## The plan

| Cords | What they are |
|---|---|
| p1, p2 | 2,170 and 3,343 (with a side cord of 304): **not explained** |
| p3 | 4,657: probably the grand total. The next two add up to 4,647, one knot less |
| p4 | 2,979: total of the first half |
| p5 | 1,668: total of the second half |
| p6–p20 | totals of the first half, by column |
| p21–p34 | totals of the second half, by column |
| p35–p127 | first half: seven groups |
| p128 | a bunch of loose camelid fibre cords round the main cord: **the border between the halves** |
| p129–p216 | second half: seven groups |

## All numbers

Columns follow the order of the cords and their colours. `?` is a cord whose number is lost, `~` a damaged cord, `+` the number on side cords. Groups are numbered as in the data, from 0.

| Group | 0 | A | B | C | D | E | F | G | H | I | J | K | L | M |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Totals 1** | 2 | 142 | 70 | ? | 40 | 570 | 11~ | 10 +30 | 3 | 92 | ? | 160 | 650 | 768 |
| 6 | ? | 20 | 30 | ? | 0 | 60 | 1 | 5 +1 | 1 | 20 | ? | 20 | 60 | 110 |
| 7 |  | 10 | 30 | ? | 10 | 50 | 1 |  | 1 +7 | 10 | ? | 10 | 50 | 110 |
| 8 | 1 | 20 | 57 | ? | ? | 80 | 2 | 6 | 3 | 4 | ? | 80 | 140 | 30 +70 |
| 9 |  | 20 | 20 | ? | 10 | 140 | 2~ +1 | 6 | 1 +1 | 10~ |  | 20 | 140 | 100 |
| 10 |  | 20 | 40 | ? | 20 | 130 | 2 +2 | 4 | 0 | 20 | ? | 0 | 110 | 300 |
| 11 |  | 16 | 10 | ? | 0 | 60 | 2 +2 |  | 1 +2 | 8 | ? | 17 | 80 | 30 |
| 12 |  | 20 | 20 | ? | ? | 50 | ? |  | 2 +2 | 20 | ? | 40 | 70 | 18 |
| *loose bunch* | | | | | | | | | | | | | | |
| **Totals 2** | 0 | 140 | 104 | ? | 40~ | 430 | 12 | 5 +106 | 3 | 13 |  | 85 | 400 | 230 |
| 14 |  | 20 | 0 | 0 | 0 | 38 | 0 |  | 0 | 0 | ? | 0 | 60 | 0 |
| 15 |  | 29 | 30 | 30 | 10 | 90 | 4 | 4 | 3 +1 | 0 | ? | 20 | 90 | 20 |
| 16 |  | 20 | 20 | 0 |  | 50 | ? | 3 | 1 | 0 | ? | 0 | 50 | 30 |
| 17 |  | 30 | 30 | 10 +10 | 10 | 60 | ? | 4 | 2 | 3 | ? | 0 | 60 | 20 |
| 18 |  | 20 | 20 | 20 | 20 | 20 | ? | 2 | 3 |  | ? | 20 | 40 | 10 |
| 19 |  | 10 | 20 | 20 | 0 | 80 | ? | 4 | 0 +1 | 0 | ? | 40 | 60 | 90 |
| 20 |  | 40 | 20 | 0 | 0 | 60 | 1 | 2 | 1 +1 | 7 | ? | 5 | 60 | 90 |

Three cords without a place in this order are left out of the table: p70 (1), p117 (20) and p121 (lost). So are p20, p34 and p127, which are empty.

The large columns hold mostly round tens (81 of 88 numbers). The small columns F, G and H never go above 6.

## How well the columns add up

| Column | Totals 1 | Groups 6–12 | Totals 2 | Groups 14–20 |
|---|---:|---:|---:|---:|
| D | **40** | **40 (2 lost or damaged)** | **40** | **40** |
| E | **570** | **570** | 430 | 398 |
| I | **92** | **92 (1 lost or damaged)** | 13 | 10 |
| L | **650** | **650** | 400 | 420 |
| M | **768** | **768** | 230 | 260 |
| F | 11 | 15 (2 lost or damaged) | 12 | 5 (4 lost or damaged) |
| K | 160 | 187 | **85** | **85** |
| A | 142 | 126 | 140 | 169 |
| B | 70 | 207 | 104 | 140 |
| G | 10 +30 | 22 | 5 +106 | 19 |
| H | 3 | 21 | 3 | 13 |

Bold: exact. C and J cannot be checked, because their totals are lost or missing. Most of their cords are dark (KB) and broken off.

- **The 768 needs a side cord.** In column M, one cord holds 30 and its side cord 70. Only with both is the total right. So side cords count here.
- **Columns A, B, G, H and K in the first half do not fit**, B by far (70 against 207). I have no explanation.

## How sure

| Check | Result |
|---|---|
| Columns that fit exactly | 5 + 2. Other divisions of the 14 groups: 0.5 + 0.5 on average. As many in all: 1 of 3,432, the real one |
| Distance of all totals from their columns | Smallest of all 3,432 for the real division |
| The second half alone, exact columns | As many in 216 of 3,432 divisions, so weak by itself |
| 2,979 and 1,668 as totals of the halves | Known numbers come to 2,720 and 1,649. That leaves 259 and 19 for the lost cords. Only 78 of 3,432 divisions stay below both totals |

**This was not blind.** I noticed the sums by eye before I wrote the code. I set the columns from colour and order, but I knew some sums by then. The count over all divisions does not depend on that choice alone, because every division uses the same columns. It also holds with p190 as recorded (see below).

## What the account tells about lost and wrong numbers

- **p190 is recorded as 100, but it must be 10.** Its one knot sits at 14.5 cm. All other hundreds sit between 7.5 and 11 cm, and the tens between 12.5 and 17. With 100, the second half would also exceed its total of 1,668. I use 10.
- **The lost total p24 (column C) was probably 100.** The other totals of the second half come to 1,568, and the total of that half is 1,668. The column itself adds up to 90.
- **The two lost totals p10 and p16 (columns C and J) were probably 431 together**, for the same reason: 2,979 less 2,548.

The last two assume that p4 and p5 are exact and that side cords count.

## What is known already

- The [Khipu Field Guide](https://www.khipufieldguide.com/catalog/KH0435.html) counts 85 possible sums on this khipu. The five on its [page of sums by position](https://www.khipufieldguide.com/notebook/fieldmarks/indexed_pendant_sum/html/KH0435.html) mix colours and are not these columns.
- I found no description of the halves and the totals there or in the reports of the author of the data. I could not open all pages of the Field Guide.
- Gary Urton's *Quipus de Pachacamac* (2014) and *Inka History in Knots* (2017) mention this khipu, according to the Field Guide. I have not seen them. So I cannot say that the plan is new.

## Limits

- 29 cords of the 14 groups have lost their number. An exact total may hide a lost number, and a misfit may come from one.
- The place of a few cords is uncertain, above all in columns F to I, where cords are missing.
- What the columns and groups stand for cannot be read from the numbers.

## Best next step

**Search all khipus for groups of totals like these.** My [earlier search](../total-rows/README.md) for rows of totals missed UR197, because it compared cords by position in groups of equal size. Here the groups have 12 to 15 cords, and only colour and order show the columns. A search that lines up groups by colour, and allows for broken cords, could find more accounts with this plan.

*Done: [UR149 stands out, though the search sees only part of them](../totals-by-colour/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur197-reading/reading.py
```

It takes a few seconds. The stages are `table`, `sums`, `luck` and `more`.

Source: cords in `data/maestro_cuerdas.csv`.
