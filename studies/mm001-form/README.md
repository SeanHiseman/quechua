# What does the repeated form on MM001 hold?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](form.py) · [Reproduce](#reproduce)

**MM001 is one form filled in seven times, and different places in the form hold different kinds of number.** Some places hold the same small amount every time, some hold only full tens, and some hold exact counts. No place is regularly the total of others: the "exact total" that started this study holds in round 1 and fails in rounds 4 to 7.

MM001 has 264 main cords and is thought to come from Huacho, on the coast north of Lima. I divided it into rounds using colours, spacing and breaks, with the numbers hidden. All but 8 of its cords fit.

## The form

Every account has nearly the same colours in the same order: white (yellow-brown in account 4), green, yellow-brown, brown, green, dark brown, white. Each round runs:

| Part | Cords | What it holds |
|---|---:|---|
| Account 1 | 4–8 | **Left empty.** Outside its green, yellow-brown and extra black-brown cords, all 33 cords are 0 (two are broken) |
| Account 2, rounds 5–7 only | 8 | First cord 237, 461, 363 (broken) |
| Account 3 | 7 | First cord 180, 181, 212, 204, 155, 203, 212 |
| Mottled cord | 1 | 40, 0, 20, 0, 0, 0, 0 |
| Set of four | 4 | 20, 10, 10, then an amount that changes: 10, 0, 30, 50, 30, 0, 30 |
| Account 4 | 7–9 | First cord 100, 40, 10, 10, 10, broken, 5 |
| Two more sets (one in round 3) | 4 each | 20 or 10, then 10, 10, 10 |

A loop cord ties four cords together between rounds 4 and 5: 50, 46, 40 and 36. They are among the 8 that do not fit the form. Two more loops sit between rounds 5 and 6.

## Three kinds of number

| Kind | Where | Evidence |
|---|---|---|
| **Fixed** | The sets of four | 8 of 19 whole sets read exactly 20, 10, 10, 10. Dealing out this khipu's numbers at random 20,000 times never gave more than 2. The third cord is 10 in 20 of 20 |
| **Full tens** | Green and yellow-brown, places 2 and 3 of an account | 21 of 24 numbers of 20 or more are full tens |
| **Exact** | First cord of accounts 2 and 3 | 1 of 9 is a full ten (p = 0.0001 against the row above) |

So the round numbers are not just the recorder rounding large amounts: 212 and 203 are exact, while 100, 200 and 450 stand beside them. One reading is that some amounts were set in advance and others were counted. The khipu does not say what they were amounts of.

*Corrected the same day.* Two cautions came out of [the follow-up](../round-places/README.md). A cord with a lost end can look round. With intact cords only, the figures are 15 of 18 against 1 of 7 (p = 0.003), so the difference stands but is weaker. And an exact number need not be a count: on AS156 exact numbers come from sharing out a round total.

The empty first account matters too. Its cords were made in the right colours and left without knots. That fits what [white cords](../white-cords/README.md) showed: **colour marks the place in the form, whether or not there is anything to record.**

## What failed

- **Totals.** In account 3 the first cord equals the sum of the others in round 1 (180 = 110 + 2 + 40 + 4 + 4 + 20), the only round where no cord of it is broken. In rounds 4 to 7 the others already add up to more than the first cord, so it cannot be their total there. Rounds 2 and 3 cannot tell. One exact case is not enough under the rules: exchanging first cords at random does as well 13% of the time. No other account gives an exact sum.
- **Sums between places.** The best rule fits two different amounts. Shuffled rounds do as well or better in 90% of tries.
- **Account 3 against account 4.** They do not rise and fall together (p = 0.90).

With seven rounds and many broken cords, only a rule that almost always holds could have been found. The answer is "none found", not "none exists".

## Found afterwards, so weaker

- **The changing cord.** After account 3 the fourth cord of the set is 10 in 1 of 7. In the other sets it is 10 in 13 of 13 (p = 0.0002). That one cord seems to carry the news in an otherwise fixed set.
- **Second green cord and last white cord.** In accounts 3 and 4, when the green one is 0 the white one is 10 or less (5 cases). When it is above 0 the white one is 16 or more (7 cases). p = 0.013, allowing for all 21 pairs of places.
- The "full tens" and "empty account" results also come from looking at the filled-in form.

## Limits

- One khipu. The same colour order turns up only once elsewhere, on UR015. The set 20, 10, 10, 10 on UR190 is no more common than luck gives.
- I divided the rounds by eye. I had already seen most numbers up to p154 and from p218 to p249, though not their place in the form.
- An earlier study (report 09 of *What the khipus add up to*) noticed the runs of 10, 10, 10 here, and report 11 lists MM001 among khipus with repeated equal amounts. The form with its seven rounds is what this note adds.

## Best next step

Test the three kinds of number on other khipus. Take every khipu whose colours repeat as a form. Ask whether certain places hold full tens while others of the same size hold exact numbers, more than a shuffle within each khipu allows. MM001 sets the rule, so it stays out of the count.

*Done: [it is not a general habit](../round-places/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/mm001-form/form.py form sets totals rules after elsewhere rounded
```

It takes under half a minute. `FROZEN.sha256` was saved before the numbers were placed in the form. The script matches it once the block between `# >>> Added` and `# <<<` and its stage names are taken out.

Sources: cord table and notes for MM001 in `data/maestro_cuerdas.csv`; [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), reports 09 and 11.
