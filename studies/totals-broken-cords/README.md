# The search for groups of totals, with broken cords left in

Exploratory research note · 1 January 2027 · Claude Code · [Rules](RULES.md) · [Code](search.py) · [Reproduce](#reproduce)

**No further khipu with such totals turned up.** The search found all four known cases and UR149 again. The only new hit, UR212, does not hold up when read.

The [first search](../totals-by-colour/README.md) counted every broken cord as unknown, although many still carry knots. On [UR149](../ur149-reading/README.md) those knots confirmed many sums. Here they count, as a range: "1 knot at hundreds" means 100 to 199.

## Result

| Khipu | Totals that fit | Status |
|---|---:|---|
| UR1120 | 7 of 8 | known from the Aschers |
| KH0049 | 7 of 16 | known from the Aschers |
| UR1143 | 4 of 4 (3 before) | known from the Aschers |
| UR1149 | 3 of 4 | known from the Aschers |
| UR149 | 5 of 7 | found by the first search |
| UR212 | 3 of 8 | **does not hold up** |

203 khipus could be tested. By luck a whole search gives 0.17 finds.

**Why UR212 falls:** the three totals that fit are small (36, 31, 17). The largest does not fit at all: the cord has 64, the groups add up to at least 457. Two smaller ones fail too. Its own luck does as well in 9 of 2,000 rounds.

## What the broken cords added

- On UR1143 a fourth total now fits, so all four do.
- No khipu was found that the first search had missed.
- UR141 is still not found. Nearly all its cords are broken, so each sum allows too many values. It was recognised only by its likeness to UR149.

## How far the search can see

| Columns that add up | Planted totals found (191 khipus) |
|---|---:|
| all | 34% |
| 75% | 27% |
| 50% | 17% |
| 30% | 8% |

The first search found 54% of the perfect cases. But there every planted total was whole, and only 129 khipus were used. Here each total is as broken as the cord it stands on, which is closer to the truth. **So a khipu without a find is still "cannot tell".**

## Limits

- The decimal place of a broken cord is taken from the usual height of the knots on that khipu. It can be wrong.
- Whole cords keep their recorded number, even where the height suggests another place, as on p122 of UR149.
- A cord with no knots left leaves its whole column open. For this reason UR197 is found only by the first search.
- The search looks only at columns. On UR149 the loose cords with the row totals are just as telling.

## Best next step

**Look for loose cords that hold the sum of the group beside them, with broken cords as ranges.** That is the other half of the plan of UR149. [The author of the data](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) found seven khipus of this kind. UR149 was on that list at first and was then dropped. Most of its broken loose cords are recorded one place too low, which may be why. Others could have been missed in the same way.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/totals-broken-cords/search.py test
```

Each stage (`outline`, `power`, `test`) takes under a minute. [FROZEN.sha256](FROZEN.sha256) holds the hashes of rules and script from before the search.
