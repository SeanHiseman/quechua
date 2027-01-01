# What does the third cord do on UR198?

Exploratory research note · 31 December 2026 · Claude Code · [Rules, numbers and colour](RULES.md) · [Rules, last side cord](RULES-2.md) · [Test](ur198.py) · [Reproduce](#reproduce)

**No job was found for it, and the Santa account is not there.** UR198, from Nazca, has the same rows of six as the Santa and Paracas khipus, and the same white-and-brown side cord (`W:AB` or `W:MB`) on the third cord. It does not have their running account. So here the sign appears without the sums that suggested "amount added".

- **Not this account.** The rules match no better than in shuffled rows (p = 0.49). An account as exact as the one on UR087 would have been found 100 times in 100. A loose one, as on Paracas, only 58 in 100.
- **No other simple sum.** The best of 675 formulas for the third cord just misses (p = 0.051) and fails on seven other khipus.
- **The sign is not tied to third place either.** In UR198's rows of four it sits on the second cord (4 of 8) and on the big third cord (3 of 10). Which one it prefers: **cannot tell**.
- **It does not mean "last side cord".** UR198 suggested that. 67 other khipus say no (p = 0.84).

This does not rule out "amount added". That needed a different job for the third cord, and none turned up. It does remove a reason to believe it.

## The numbers

UR198 has 28 clean rows of six and, at the start, 15 rows of four: 1, small, **big**, small. In every row of six the fourth cord is the biggest.

Every skip of 1 to 8 rows was tried, both ways, with the best one also taken in each shuffle.

| Rule | Knotless cords left out | Counted as 0 |
|---|---:|---:|
| 2 + 3 = next 2 + its side cords | p = 0.69 | p = 0.04 |
| 4 + 5 = next 4 + its side cords | p = 0.38 | p = 0.72 |
| 6 = next 5 + its side cords | p = 0.41 | p = 0.70 |
| All three | p = 0.49 | p = 0.03 |

The right-hand column is not evidence of an account. It comes from a skip of six rows, where several matches are 0 + 0 = 0 or 1 + 0 = 1, and the big fourth cord fits in 2 of 22 rows. The rules fixed the left-hand column as the one that counts.

The third-cord rule cannot be judged alone. Its numbers are so small that a planted rule was found only 30 to 47 times in 100 at Santa strength.

The best other formula was "side cords of the third = previous second + previous sixth", in 4 of 10 rows. On seven khipus with the same rows it fits 1 of 80, where chance gives 3.6.

## The colour

In rows of six, the third cord is also the cord just before the big one. Rows of other shapes separate the two. Pendants with the sign, out of those with side cords:

| | Just before the big cord | Third cord |
|---|---:|---:|
| UR198, rows of four | 4 of 8 | 3 of 10 |
| Other khipus with a clear big cord | 1 of 60 | 2 of 80 |

- **UR198:** no preference (p = 0.80 and 0.65). A real one would have been found only 30 to 41 times in 100.
- **Other khipus:** the sign is almost absent, and all three cases are on UR1096. They cannot answer the question.

## Is it the last side cord?

On UR198, where a pendant mixes marked and unmarked side cords, the last is marked in 8 of 10 cases (4.2 expected). I noticed this after seeing the colours, so I fixed a [second rule](RULES-2.md) and tested it elsewhere.

| 67 other khipus, 253 pendants | |
|---|---:|
| Last side cord marked | 84 |
| First side cord marked | 76 |
| Expected by chance | 95.8 |
| Last above first, one vote per khipu | p = 0.84 |
| Last above chance, by pendant | p = 0.95 |

A habit on 30% of pendants would have been found 96 times in 100. At most, this is a habit of UR198's maker.

## Marked and unmarked third cords

Not planned. In UR198's rows of six, 8 of 14 third cords with side cords have the sign. (The earlier study counted 8 of 15, with one more row cut from a group of nine.) They do not differ clearly from the other 6 in value, number or sum of side cords, neighbouring values or place on the khipu. The nearest is the size of the big cord beside them (average 19.9 against 12.0, p = 0.08, one of six comparisons).

## What changed along the way

- One account test had been run before the rules were written. RULES.md says so.
- The formula test gave p = 0.042 with 400 shuffles and 0.051 with 1,000. The check on other khipus was added after the first of these and before that check was run.
- A filter for copied khipus did nothing because of a mistake. It was replaced by a check that no two khipus in the comparison are known copies. No result changed.
- The "last side cord" test leaves out 21 khipus whose side cords were often recorded out of order or from the bottom up. This was decided before the order of colours was read.

## Limits

- One khipu, with small numbers: most cords are 1 to 5.
- A loose account, or one that skips irregularly, could still be there.
- The sign is common. 562 pendants on 115 khipus have it, so its meaning, if it has one, may not be about this form at all.
- Colour names depend on the recorder. On UR198 the two catalogues agree on the sign for all 109 side cords, but they share observations.

## Best next step

Stop asking where the sign sits and ask what the marked cord counts. The same 67 khipus have 253 pendants with marked and unmarked side cords together. On each, compare the knots: is the marked one regularly smaller, larger, or equal to something nearby? Place in the row cannot interfere, because both kinds hang from the same pendant. On UR198 the marked ones are often just 1, so UR198 has to be left out.

*Done: [no link with the number was found](../side-cord-numbers/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur198-third-cord/ur198.py numbers power layouts plant colour after order_plant order
```

Name the stages: without them the script stops, because the study it borrows from adds its own stage names. It takes under a minute and uses the loader and exact test of [account-roles](../account-roles/README.md). `FROZEN.sha256` was saved before the colour run and `FROZEN-2.sha256` before the last-side-cord run. The first matches the script once the block between `# >>> Added` and `# <<<`, its stage names and its `sqlite3` import are taken out.

Sources: [account-roles](../account-roles/README.md); David Bonilla's package of 24 November 2026 ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)), which first described UR198 as a khipu of the six-cord family without the running account; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), report 14.
