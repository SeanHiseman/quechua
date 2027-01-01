# Why do white main cords carry larger numbers?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](white.py) · [Reproduce](#reproduce)

**Because of where they hang, not because they are white.** White cords tend to occupy the places that hold larger numbers. When a place is white in some groups and coloured in others on the same khipu, the white cords are not clearly larger. White does not mean "large".

| Comparison (rank of the number, 0 to 1) | Lean to white | By khipu | By cord | Khipus up / down |
|---|---:|---:|---:|---:|
| Neighbours in the group (known) | +0.115 | p = 0.0002 | p < 0.0001 | 170 / 100 |
| Without first cords | +0.078 | p = 0.009 | p < 0.0001 | 135 / 86 |
| Without first cords and exact totals | +0.081 | p = 0.005 | p < 0.0001 | 135 / 86 |
| **1. Same place in other groups** | +0.059 | p = 0.019 | **p = 0.93** | 66 / 62 |
| **3. All-white groups against groups without white** | +0.042 | p = 0.55 | p = 0.32 | 36 / 25 |

The rules needed both p-values below 0.0167.

- **Question 1 fails: place only.** An effect as large as the known one would have been found 100% of the time. One half as large would be missed about half the time, and the vote by khipu leans that way, so a small effect of colour is not excluded.
- **Being first is not the whole story.** White cords stand first more often than chance (1,230 of 2,130 mixed groups, 810 expected), but the effect survives without first cords and without totals. It belongs to whichever place is white on that khipu.
- **Question 3: cannot tell.** That test was weak from the start (26%).

## Light against dark

With white left out, lighter cords also carry larger numbers than darker ones (question 2: lean +0.087, p = 0.002 by khipu and 0.005 by cord, 175 khipus up and 126 down). Under the fixed rules this passes as "a scale from light to dark".

**I do not think it stands.** The rule forgot to hold the place fixed. In the same place in other groups the lean drops to +0.021 (p = 0.36 and 0.17, 81 khipus up and 79 down). That follow-up was not planned, but it would have found a lean of +0.09 in 96% of trials.

## What it means

- On many khipus the lighter columns are the larger ones. That is a habit in how columns were coloured. Reports 10 and 11 of *What the khipus add up to* already suggested that a white first column is the main category, not a total.
- Colour is then a label for the column. It does not carry the amount, and a white cord in another column is not larger.
- With this, no colour tested in this series marks an amount or a job in the accounts by itself: not white-and-brown, not dark brown, not white.

Groups do not in general run from large to small (first half against second half: 254 khipus up, 227 down).

## Limits

- Question 1 can only use places that change colour: 156 khipus. Where a column is always white, colour and place cannot be separated.
- Only cords with an intact, knotted end and a number are used.
- Colour names and lightness depend on the recorder. Comparisons stay within one khipu.
- The rules and the test did not change after the results. The same-place check for light and dark, the first-half check and the count of first cords were added afterwards.

## Best next step

Read each column as a category. Find khipus that share the same column colours *and* the same share of the total in each column. That would test whether a colour names the same category on different khipus. Report 22 looked at such forms in pairs and found only this weak white-first habit, so begin with khipus from one place.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/white-cords/white.py count power test after
```

It takes about a minute and a half, most of it `power`, and uses the list of copied khipus from [account-roles](../account-roles/README.md). `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: [side-cord-numbers](../side-cord-numbers/README.md); [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6), reports 02, 10, 11 and 22.
