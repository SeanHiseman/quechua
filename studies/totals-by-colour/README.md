# Which other khipus have groups of totals marked by colour?

Exploratory research note · 1 January 2027 · Claude Code · [Rules](RULES.md) · [Code](search.py) · [Reproduce](#reproduce)

**One stands out: UR149.** I had seen some of its sums before and thought they might be chance. Read in full, [it is a set of tables with row and column totals](../ur149-reading/README.md).

The search also found four cases again that the Aschers described. Of 200 khipus without known totals, none holds up.

For the others this is a weak no. The search finds only about half of the perfect cases and a quarter of those where half the columns fit. Most khipus could not be tested at all.

[UR197](../ur197-reading/README.md) raised the question. Its groups differ in size, so only colour and order show which cords belong together. This search lines cords up the same way.

## What it found

The limit was a score of 1.13.

| Khipu | Score | Totals that fit | Known? |
|---|---:|---:|---|
| UR1120 | 20.8 | 7 of 8 | yes, from the Aschers |
| KH0049 | 15.2 | 7 of 16 | yes, from the Aschers (1978), as AS038 |
| UR1143 | 10.6 | 3 of 4 | yes, from the Aschers |
| UR1149 | 7.9 | 3 of 4 | yes, from the Aschers |
| UR149 | 2.2 | 4 of 5 | only from [my own earlier search](../total-rows/README.md), as perhaps chance |
| UR197 | 2.1 | 4 of 9 | the model for the search |
| AS066 | 2.1 | 5 of 8 | **does not hold up** |

- **KH0049 was a surprise to the search, but it is not new.** My list of known totals did not have it, because the Aschers call it AS038. So the program printed "NEW". See below.
- **AS066 is a coincidence.** Its groups hold equal shares, such as 31, 31, 32, 31. If one fits, all fit. If equal numbers count once, its score is 0.

## KH0049: what the Aschers saw in 1978

KH0049 (Lima, south coast) is a clean example of such an account, so it is worth describing:

- Six groups of 18 cords repeat one colour pattern.
- **The first group adds up the second and third**, at 14 of 15 known numbers. The other is 3 off in 27,475.
- **The second group adds up the last three**, at 7 of 16 numbers.
- **Four more of them fit if one group is moved along by one cord.** It looks as if the maker left out one cord and went on.

All this is in the Aschers' notes, including the moved cord. I found the same sums again without knowing of them. [UR122 in Gothenburg](https://www.khipufieldguide.com/catalog/KH0362.html) is a partial copy, as Chirinos showed in 2010.

## Is there anything just below the limit?

No. I checked this after the search, in two ways:

| Check | Result |
|---|---|
| Other khipus with a score above 0 | none of 199 (without AS066) |
| A looser test, with two fitting totals or more, each khipu against its own luck | p of 0.05 or less: 4 of 200 khipus, where luck gives up to 10. p of 0.01 or less: none |

The looser test gives p = 0.001 for all six real cases in the table above, the lowest it can give.

## How far the search can see

| Columns that add up | False totals found |
|---|---:|
| all | 54% |
| 75% | 42% |
| 50% | 25% |
| 30% | 9% |

These come from 129 khipus with false totals planted in them.

- **Tested: 217 of 653 khipus**, one per family. The others have fewer than three groups of like size, or no group with three numbers of 10 or more.
- **17 of the 21 khipus on my [earlier list](../total-rows/README.md) of known totals were missed.** Five could not be tested, for example because their groups are too small. In ten of the other 12, at most two columns fit in the way I searched. Their totals are probably built differently.
- So no find means "cannot tell" for a single khipu.

## Limits

- I changed how the cords are lined up six times, until UR197 came out nearly as by eye. So the search is fitted to UR197.
- AS066 itself set the limit: its equal numbers fit in any order. The limit was therefore stricter than needed. The check below the limit shows that nothing was lost by this.
- **Broken cords count as unknown, though many still carry knots.** UR141, which has the same form as UR149, was missed for this reason.
- Only exact sums count. A khipu with many sums that are one knot off would be missed.
- Totals of a group inside the same group are not searched. [The author of the data](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) knows of one such khipu, QU005.
- That author searched for tables with groups of equal size before me and also found no new one. Their report does not name UR197 as one.

## Best next step

**Repeat the search with the knots on broken cords left in.** That could show more khipus like UR141. *Done: [no further khipu found](../totals-broken-cords/README.md).*

After that: find out what the first cord of each nine counts on KH0049. Each group of 18 falls into two halves of nine. The first number of each is always the largest, and except in the first group, which has no side cords, it carries the most. The Aschers left open what it stands for. The khipu is almost complete, its totals allow checks, and there is a second copy.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/totals-by-colour/search.py test
```

Each stage takes under a minute, `power` a few. The stages are `outline`, `power`, `test`, `more` and `small`. The last two were added after the search and are marked in the code. Without them the script matches [FROZEN.sha256](FROZEN.sha256).

Sources: `data/maestro_cuerdas.csv`; notes of Marcia and Robert Ascher on AS038 and AS066 in the data.
