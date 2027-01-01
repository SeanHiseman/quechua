# Do jumps in knot height show khipus made in parts?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](height.py) · [Reproduce](#reproduce)

**Yes, on many khipus.** On 81 of 226 khipus the knots sit higher in one stretch and lower in another, far more clearly than chance allows (11 expected). On 35 of them the two stretches are well separated. On two of these, UR1149 and UR1109, the break falls exactly where Marcia and Robert Ascher ended a part, which they had set from spacing and colour.

**What the parts are for stays open.** One result that looked like a link with colour came from my method, and I have withdrawn it.

The idea came from [HP037](../knot-direction/README.md#what-this-means-for-hp037), which stayed out.

## Part A: two stretches

I cut each khipu at every cord and kept the best cut. Luck: the groups put in another order, 2,000 times.

| | Khipus |
|---|---:|
| Tested | 226 |
| p < 0.05 | **81** (11.3 expected) |
| Pass alone after correction | 46 |
| Of these, well separated: nine pairs of cords in ten | 35 |
| Of these, still so when only cords of one colour are compared | 29 |
| Of the 35, a sudden jump between ten cords and the next ten | 24 |

The other 11 of the 35 change more gradually. The cut falls between two groups on 14 of 35 (8.2 by luck), so often it lies inside a group.

Clear cases, with a sudden jump:

| Khipu | From | Cut after cord | Shift of the knots | What else changes there |
|---|---|---:|---|---|
| UR022 | Leymebamba | 94 of 266 | units 20 cm lower, tens 14 cm | tying: 3 of 94 cords tied R before, 156 of 167 after |
| QU011 | unknown (Dallas) | 38 of 118 | 7 cm higher near the cut | tying and knot direction (1 of 27 S before, 56 of 57 after) |
| **QU013** | unknown (Dallas) | 182 of 337 | 7 cm higher near the cut | tying: 1 of 181 tied R before, 111 of 155 after; **the main cord changes colour three cords later** |
| UR1149 | Ocucaje | 68 of 112 | 6 to 7 cm higher | the last part begins |
| UR1109 | Ica | 203 of 287 | 3 to 4 cm higher | the fifth of seven parts begins |
| UR199 | Pachacamac | 68 of 126 | 3 to 4 cm lower | one row after the second half begins |

**UR022** has a wooden bar as its main cord, with cords on several sides, each with 23 holes. The break may mark the step from one side to the next. I could not check which cord sits on which side. Two other khipus on a bar give no clear support: the cut is one row after the turn of the bar on UR1136, and far from it on UR1140.

Tying does not break at the same place in general. On the 12 khipus with both kinds, the cut ranks no better than other cuts (49%, luck 50%).

## QU013 is probably two khipus joined

Its main cord is MB up to 58.75 cm and YB from there on. That change lies after cord 185, and the height cut after cord 182. A random cut comes as close 2% of the time. The tying changes at the same place. In an [earlier study](../turned-pieces/README.md#qu013) I found that a passage in the second half (p286 to p317) has its columns back to front. A second piece, joined on the other way round, would explain all four signs.

Eight khipus in the test have a main cord that changes colour:

| Khipu | Colour changes after cord | Cut | Apart | A random cut comes as close |
|---|---|---:|---:|---:|
| QU013 | 185 | 182 | 3 | 2% |
| QU015 | 47 | 46 | 1 | 3% |
| QU016 | 24, 45 | 28 | 4 | 31% |
| AS021 | 27 | 41 | 14 | 49% |
| QU019 | 79, 110, 157 | 59 | 20 | 63% |
| UR118 | 102 | 44 | 58 | 71% |
| UR006 | 553 | 98 | 455 | 83% |
| QU014 | 177 | 18 | 159 | 91% |

So QU013 and QU015 fit closely, but taken together the eight do no better than luck (p = 0.47). A change of colour in the main cord is not a break in general.

## The Aschers' parts

The Aschers divided some khipus into parts by spacing and colour. I read their notes on five khipus after I knew the cuts:

| Khipu | Their parts end after cord | Cut | |
|---|---|---:|---|
| UR1149 (AS149) | 10, 68 | 68 | **exact** |
| UR1109 (AS109) | 48, 103, 153, 203, 228, 261 | 203 | **exact** |
| UR1152 (AS152) | 9, 24, 44, 56 | 35 | 9 cords off; one cord after the middle of their third part |
| AS044 | 42, 57 | 44 | two cords off |
| UR1126 (AS126) | 66, 97 | 38 | miss |

Two exact hits in five would come by luck about once in 200 tries (p = 0.005). This was not blind, because I chose the khipus after seeing the cuts. **[A blind repetition](../ascher-parts/README.md) did not confirm it as a general rule.**

**UR1149 is the most telling.** According to the Aschers, the first row of its second part holds the sums of the nine rows of the third part, place by place. The knots jump exactly where the third part begins. *Corrected on 1 January 2027: I had written that totals and details were tied in different ways. But the row of totals is tied like the entries right after it, and the jump comes 13 rows later ([total-rows](../total-rows/README.md)).*

## Part B: what happens at a jump

| At jumps, compared with other places | Khipus | p | Verdict |
|---|---:|---:|---|
| fewer shared colours | 143 | 0.0002 | **withdrawn** |
| wider gap on the main cord | 26 | 0.011 | passes, but rests on few khipus |
| the opening of the khipu returns | 120 | 0.19 | no |

**Why the colour result is withdrawn.** I compared only cords of the same colour. Where neighbours share few colours, few pairs are left, and a few pairs look "cleanly separated" by chance more easily. Jumps had 19 pairs in the middle, other places 32. Compared with places that have about as many pairs, nothing is left: p = 0.25.

The gap result passes the sealed rule (0.021 after correction) but drops to p = 0.15 without its three strongest khipus, UR1109 above all. Report t_espaciado of *What the khipus add up to* had already found that wide gaps separate groups with cords of other lengths.

## What this means

Many khipus were not tied in one go and in one manner. Different sittings, different hands or separate batches of cords would all explain it, and these data cannot tell them apart. Knot height is a trace of the making. It is not shown to be a sign for the reader.

On UR1149 and UR1109 it finds a division that the contents confirm. It does not do so dependably ([ascher-parts](../ascher-parts/README.md)).

## Limits

- Part A finds stretches, not always two clean parts. A khipu with three parts gets one cut.
- A change in how the heights were measured could look the same. Where units and hundreds move by different amounts, as on UR022, that is unlikely.
- "No break found" means little: a break of 4 cm is found on about half of the khipus.
- I rebuilt part A twice before sealing the rules, after trying it on HP037 and on planted breaks. The colour control, the pair count and the comparisons with the Aschers and the main cord were added after the results.

## Best next step

**Repeat the comparison with the Aschers blind.** Their databook describes parts on many more khipus. Fix the height cuts first, then read where their parts end, and count the exact hits. The five khipus above stay out, and so do those whose notes I read earlier. If the cuts hit again, knot height is a dependable way to find the parts of khipus that nobody has divided yet.

*Done: [the blind test does not confirm it; only clear breaks fit better than luck](../ascher-parts/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/knot-height/height.py outline power test after fair aschers
python studies/knot-height/height.py joins <quipus.csv> <grupos.csv>
```

The two tables of the second line are in `analisis/datos` of *What the khipus add up to*.

It takes about three minutes, half of it `test`, and uses six processor cores. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<`, its three stage names and the two lines that call `joins` are taken out.

Sources: knots in `data/maestro_cuerdas.csv`; gaps and notes in `data/khipu.db`; Ascher databook notes as copied in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/ds/n_databook/notas_ascher.csv`), and its report `ds/t_espaciado`.
