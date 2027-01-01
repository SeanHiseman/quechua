# Does UR166 balance, and do other khipus?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](balance.py) · [Reproduce](#reproduce)

**Perhaps, but it is not proven.** On UR166 the same amount seems to stand on both sides of a top cord, with one knot wrong. Place and colour support that. But the sum alone could be chance (p = 0.02, on a case I picked because it stood out), and **no other khipu confirms such a habit**. All three tests fail.

## UR166

| Where | Cords | Sum |
|---|---|---:|
| Before | 38 + 169 + 319 + 86 | 612, exact, with its own top cord |
| Before | 56 + 250 + 365 + 134 | 805, exact, with its own top cord |
| **Top cord** | | **1,417** = 612 + 805 |
| After | 90 + 636 + 641 + 150 | 1,517 |

That 1,417 is 612 + 805 was already published by the [author of the data](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6). The group after it is the open question.

**For a balance:**

- **Place.** The top cord sits at 6.5 cm on the main cord, where the group after it begins. The total of 805 sits at 5.0 cm. On UR166, each of the three other totals where this can be decided (612, 805 and 17) stands nearest to the group it adds up.
- **Colour.** The cord is W-AB, like the last two cords of the group after it. No other cord on UR166 has that colour. One of the two records of this cord gives its colour as AB instead.
- **Sum.** The group misses 1,417 by exactly one knot in the hundreds. About 2% of numbers like 1,417 would fit as well.

**Against it:**

- I saw the near match first and then asked the question. Among many khipus, a few such cases come up by chance.
- Place is no general guide. On 8 of 11 khipus the totals stand nearer to the group they add up, but on AS006, AS044 and QU009 most stand nearer to another.
- Nothing shows which knot would be wrong.

## Other khipus

| Test | Cases | Found | By chance | p | Corrected for three tests |
|---|---:|---:|---:|---:|---:|
| 1. A total that fits one side also fits the other, exactly or within one knot | 28 | 2 | 1.3 | 0.37 | 0.37 |
| 2. A total that fits neither side misses by one knot | 227 | 17 | 12.9 | 0.11 | 0.22 |
| 3. Neighbouring groups have equal totals made of different numbers | 885 | 15 | 10.3 | 0.063 | 0.19 |

- **Test 1 cannot tell.** It finds the effect in only 34 of 100 trials if one total in ten balances. Its two hits, 18 on AS069 and 15 on UR087, are small numbers that fit easily.
- **Test 2 is a fairly firm no** for a common error: if 5% of the totals missed by one knot, it would have found that in 86 of 100 trials. So "one knot wrong" is possible on UR166, but the other khipus do not make it likely.
- **Test 3 just misses.** Against groups in another order, equal neighbours are clearly more common (14 against 4.4, p = 0.0001). Much of that comes from neighbours being of similar size anyway. With that taken into account, p is 0.063. The rules count the larger p.

## A better lead: UR197

One hit of test 2 is unlikely to be chance (0.7%). UR197 from Pachacamac has 216 main cords in our data and opens like this:

| Cords | Numbers | Sum |
|---|---|---:|
| 1–2 | 2,170 + 3,343 | 5,513 |
| 3 | 4,657 | 4,657 |
| 4–5 | 2,979 + 1,668 | **4,647** |

After a small cord follow groups of up to 15 cords in a fixed order of colours. The sum of cords 4 and 5 misses cord 3 by one knot in the tens. I did not find this in the reports of the data's author. It is one hit among 227, so it needs its own test.

## Limits

- The Aschers and others have described equal sums on single khipus. I did not check every hit against their notes.
- Many groups have a broken cord and cannot be added up.
- The check of positions came after the result.

## Best next step

**Read UR197 from end to end.** It opens with five large numbers, and the groups after it repeat the same columns. Arithmetic can show whether the large numbers add up those columns, for instance all white or all MB cords. If they do, colours would mark what each total covers.

*Done: [yes, UR197 is an account on three levels](../ur197-reading/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur166-balance/balance.py outline power test after
```

It takes about a minute and a half. `FROZEN.sha256` seals the rules and the script. `balance.py` matches once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: cords in `data/maestro_cuerdas.csv`; positions in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) (`analisis/datos/grupos.csv`).
