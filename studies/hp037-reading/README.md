# HP037 read from end to end

Exploratory research note · 31 December 2026 · Claude Code · [Rules](RULES.md) · [Script](reading.py) · [Reproduce](#reproduce)

**HP037 records four round numbers, 100, 200, 500 and 1,000, nearly always with a third added.** All 16 uneven large numbers fit this. Which cords belong together cannot be told from the numbers or the colours. The knots show that the khipu has two parts, tied in two different ways. The published record does not mark them.

HP037 (KH0567, MNAAHP 4202) comes from Huacho. It has 26 main cords and six side cords.

## All the cords

`~` is a broken cord. S and Z are the two ways a knot can be tied.

| Cords | Group | Knots | Numbers | Colours |
|---|---:|---|---|---|
| 1–4 | 1 | S | 134, 133, 266, 1,334 | W, MB, BG, AB |
| 5–6 | 2 | S | 1,434 (side cord 90), 40 | W, MB |
| 7–8 | 3 | S | 20 (side cord 40), 133 | MB, W:MB |
| 9–12 | 4 | S | 40, 40, 40, 40 | R0, RL, BG, W:RM |
| 13–14 | 5 | S | 133, 267 | MB, W:MB |
| 15–16 | 6 | S | 266, 266 | W:AB, AB |
| 17 | 7 | S | 666 | W |
| 18–19 | 7 | **Z** | 134, 133 | MB, MB |
| 20–22 | 7 | Z | 666, 667, 667 | RM, MB/RL, RM |
| 23–26 | 7 | Z | 500 (50), 500 (50), 300~ (20), 500 (10) | W, MB, RM/KB, W:KB |

## A third added

| Round number | With a third | On the cords |
|---:|---:|---|
| 100 | 133.3 | 133 four times, 134 twice |
| 200 | 266.7 | 266 three times, 267 once |
| 500 | 666.7 | 666 twice, 667 twice |
| 1,000 | 1,333.3 | 1,334, and 1,434 with 100 more |

Without that extra 100, the 16 cords add up to 7,199. The exact figure is 7,200.

The same numbers are also thirds of 400, 800, 2,000 and 4,000, as I first described them. Arithmetic cannot separate the two. I now prefer "a third added", for one reason: 500 also stands on this khipu without the third, three times, while 400, 800, 2,000 and 4,000 never appear.

The broken 300 ends just below its hundreds knots, so its tens and units are unknown.

## Which cords belong together: cannot tell

| Full hundreds made by | Found | Luck | p |
|---|---:|---:|---:|
| Whole cords of one colour | 2 | 0.9 | 0.22 |
| Two or three neighbours | 4 | 3.7 | 0.51 |

Neat sets such as 133 + 267 = 400 and 666 + 667 + 667 = 2,000 are what thirds give by themselves when they stand side by side. They are no proof that three shares of one total were meant.

## Two parts

Every knot up to cord 17 is tied S, and every knot from cord 18 on is tied Z. Report 06 of *What the khipus add up to* had already noted that HP037 changes just once. Only 15 khipus in the database have five or more main cords with tens and hundreds knots in each direction, and on four of them the direction changes once.

- **The knots also sit at other heights.** The hundreds are at 2.5 to 4.0 cm in the first part and at 5.5 to 7.0 cm in the second. Tens and units do not overlap either ([table](../knot-direction/README.md#what-this-means-for-hp037)). I added this after the test of knot directions.
- The record puts cords 17 to 26 into one group, all at 19.5 cm. The change falls inside it, after the first cord. So the last ten cords may have been lumped together.
- **Both parts begin with 134, then 133.** 134 occurs only twice on the khipu, on cords 1 and 18. By luck both would open a part 1 time in 325. But I noticed this after looking at everything, so it is a hint and not a result.
- The side cords differ too: two on 17 cords in the first part, four on nine cords in the second, all on the last four cords.

A second hand, a second sitting or a second account would all explain this.

## Not a wider habit

I tested blind whether 133/134, 266/267, 666/667 and 1,333/1,334 are common on 334 other khipus. They are not: 33 cases against 38.0 for numbers close by (p = 0.85). Three khipus have two of the four (UR234, AS115, UR004), as scattered single cords.

## Limits

- One khipu, read by eye. The tests on colours and neighbours were not blind.
- Eleven of the 26 main cords have no confirmed end. One is broken and ten are recorded as "unknown".
- The master table gives wrong positions in centimetres for HP037. The order of its cords is right. `khipu.db` has the right positions, which I used.
- While checking this I found a mistake of my own in the script that loads the cords. It is [fixed](../turned-pieces/README.md#a-fault-in-our-data), and it does not affect HP037.

## Best next step

Test whether **a change of knot direction marks a new part**. Report 06 names 23 khipus where directions come in blocks. If a change marks a new part, it should fall between groups more often than luck gives, and the cords after it should repeat the start of the khipu in number or colour, as on HP037. HP037 would stay out. That could give a sign of structure that needs no numbers and no translation.

*Done: [colours change there slightly more often, the opening does not return](../knot-direction/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/hp037-reading/reading.py read groups others knots
```

It takes a few seconds. `FROZEN.sha256` was saved before the tests. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: cord table in `data/maestro_cuerdas.csv`; knots and positions in `data/khipu.db`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 06; [even-shares](../even-shares/README.md).
