# UR149 and UR141 read from end to end

Exploratory research note · 1 January 2027 · Claude Code · [Code](reading.py) · [Reproduce](#reproduce)

**UR149 is a set of tables, and its plan can be read.** Each table has three rows of eight cords: a total row, then two rows that add up to it, column by column. After each row hangs a loose cord with the sum of that row. UR141, a smaller khipu in the same museum, is one table of the same form.

Both are in the Museo Regional de Ica, with neighbouring numbers (00253-02 and 00254-02). UR149 comes from the Hacienda Ullujalla y Callengo; for UR141 no place is recorded.

## The best preserved table

UR149, cords p103 to p129. *Italic*: worked out, because the cord is lost.

| | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Loose cord |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Total row | 6 | 195 | 33 | 36 | 234 | 34 | 35 | 27 | **601** |
| First part | 3 | 95 | 21 | 22 | *121* | 22 | 23 | 17 | **324** |
| Second part | 3 | 101 | 12 | 14 | 113 | 12 | 12 | 10 | **277** |

- Six of the seven columns that can be checked are exact, and so are 601 = 324 + 277 and the last row.
- Column 2 gives 196, one more than the 195 on the cord. With 196 the first row also gives exactly 601. So one turn is missing there.
- **The lost 121 follows in two ways**, from its row and from its column.

## The other tables

| Table | State |
|---|---|
| UR149, groups 2, 4, 6 | mostly broken, total 50x |
| UR149, groups 8, 10, 12 | total 48x = 241 + 2xx; column 7 exact, nothing contradicts |
| UR149, groups 14, 16, 18 | total row: 525; parts lost. The row fits |
| UR149, groups 20, 22, 24 | total 572 = 303 + 269. Two columns exact, one is one off, one is one ten short (p77: 160 for 174). p101 is broken; row and column both give 15 |
| UR141, groups 1, 3, 5 | total 650 = 34x + 306. All broken cords leave room for the sums, none contradicts |

Columns 2 and 5 always hold the most. Column 1 holds 3 in every part row where it can be read, and 6 in the total rows. What the columns stand for cannot be read from the numbers.

## How sure

- **The plan of the best table is solid.** Of 1,092 ways to take one row and two others, it has 7 fits within one and no contradiction. The next best has 3.
- **The table in groups 20 to 24 comes second among all 1,092.** The others are too broken to prove it alone, but they stand in the same order and nothing in groups 2 to 18 contradicts it.
- **This was not blind.** The [search](../totals-by-colour/README.md) pointed to four columns. I saw the rest by eye.

## Numbers recorded one place too low

On broken cords the decimal place is hard to see. I took it from the height of the knots: hundreds at 1.5 to 6.5 cm, tens from 9.5, units from about 18. So p122 is 101 and not 11, p51 is 100 and not 10, and p30 is 160 and not 16. The Khipu Field Guide also has 101 for p122. On p30 the six knots are recorded as a long knot, which does not suit tens, so that one is less sure.

The last group (p130 to p138) has its units at 12 to 13.5 cm. There the heights do not work, and the recorded values stand. The code prints wrong values for it.

## What is known already

- The [Khipu Field Guide](https://www.khipufieldguide.com/notebook/fieldmarks/indexed_pendant_sum/html/KH0389.html) lists ten column sums of UR149, among them eight of those here, and [one of UR141](https://www.khipufieldguide.com/notebook/fieldmarks/indexed_pendant_sum/html/KH0381.html). They are a computed list. I found neither the row totals nor the plan there.
- The [author of the data](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) had already paired UR149 and UR141, because columns 2 and 5 are the largest on both.
- Gary Urton recorded both khipus and names them in *Inka History in Knots* (2017, p. 263). I have not seen that page. Tom Cummins shows UR149 in an essay of 1994, which I have not seen either.
- A web search found no description of the plan. A [new study of the Field Guide data](https://arxiv.org/abs/2610.38580) (October 2026) does not mention either khipu. The plan may be new, but without those two books I cannot say so.

## Best next step

**Repeat the search for totals with the knots on broken cords left in.** So far broken cords counted as unknown. That is why the search saw only four columns here and missed UR141.

*Done: [no further khipu found](../totals-broken-cords/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur149-reading/reading.py
```
