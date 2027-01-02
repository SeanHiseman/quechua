# Do khipus from different places fill in one form of nine places?

Exploratory research note · 2 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Script](form.py) · [Reproduce](#reproduce)

**No. They share the layout, not the content.** Several khipus from the coast are built from sets of nine cords with a coloured pair at places 3 and 4. But on the khipus not used to form the idea, the other places do not rise and fall as they do on KH0049 and KH0461. So the nine places cannot be read as one list of fixed categories.

[KH0049](../kh0049-reading/README.md) and KH0461 (UR223) had suggested such a list: their profiles agree at 0.87.

## Result

Typical size of each place against the middle one of its set. Sets with the pair at places 6 and 7 are read from the other end.

| Khipu | From | Sets | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | Agreement |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Profile** (KH0049, KH0461) | south coast, Ica | 16 | 0.91 | 1.10 | 0.59 | 0.94 | 1.40 | 1.11 | 1.04 | 0.71 | |
| UR1140 (KH0156) | Nazca | 19 | 0.42 | 0.96 | 0.96 | 1.15 | 1.26 | 0.87 | 1.10 | 1.04 | +0.17 |
| UR1136 (KH0152) | Nazca | 15 | 0.32 | 0.97 | 0.80 | 1.03 | 1.05 | 1.19 | 1.10 | 1.01 | +0.25 |
| HP056 (KH0587) | unknown | 9 | 1.01 | 1.23 | 1.02 | 0.85 | 0.98 | 1.02 | 1.00 | 0.69 | +0.38 |

The two Nazca khipus count as one vote. Together the score is +0.29.

| Compared with | p | Without UR1140 | Without UR1136 | Without HP056 |
|---|---:|---:|---:|---:|
| Places shuffled | 0.11 | 0.13 | 0.16 | 0.23 |
| Shuffled, pair kept at 3 and 4 | 0.040 | 0.071 | 0.068 | 0.22 |
| Ordinary sets of nine without a pair (19 khipus) | 0.16 | 0.15 | 0.22 | 0.33 |
| Places 2 to 4 kept, only 5 to 9 shuffled | 0.019 | 0.020 | 0.035 | 0.22 |

The rules asked for p < 0.05 in all four, also with any one khipu left out. Two of the four fail, and nothing is left without HP056.

## What holds up

- **The pair holds real amounts.** On KH0461, UR1140, UR1136 and HP056, 85 of 87 whole cords in the pair carry numbers, about as large as those at places 5 to 9. The earlier reports treated the pair as a divider and left its numbers out.
- **The pair is not always low.** Place 4 is small on KH0049 and KH0461, but ordinary on UR1140 and HP056.
- **The low second place is local.** It is clear on the two Nazca khipus and absent on HP056.

## What stays open

HP056 agrees well with the profile at places 5 to 9 alone (+0.87). An earlier report had already seen it fit KH0461 there and found that chance does as well when the best order is sought. It is one khipu of unknown origin, so I make nothing of it.

Of the khipus compared before the rules were set, HP010 agrees at +0.64, QU002 at +0.66 and UR085 at +0.23. HP030 has too few whole cords by these rules. HP010 and QU002 helped suggest the idea, so they cannot confirm it.

## Could it have worked?

Mostly. Planted profiles that stray as far as KH0049 and KH0461 do from each other are found in 99% of trials. If they stray twice as far, 68%; three times as far, 36%. With nothing planted, 2.5%.

So a close common form is excluded for these khipus, and a loose likeness is not. The answer rests on **two independent places at most**: Nazca, and wherever HP056 came from.

The new khipus were not fully blind. Earlier reports had printed their profiles without the pair, though never beside KH0049.

## What this means for KH0049

The test had a chance to weaken one open reading, "nine sub-units of one community". It did not. Different content in the same layout is what one would expect if each community filled in its own units. It is also what different goods would give.

## What was known already

The layout, the rule for turning a set round and the large first place come from *What the khipus add up to*, [`n_ficha_nazca`](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/n_ficha_nazca/informe.md) and [`n_ur1140_nazca`](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/n_ur1140_nazca/informe.md). It also found no shared order between UR1140 and UR1136 after the pair. David Bonilla (P195) found that tables of nine tend to put the largest number first. New here: KH0049, the numbers of the pair, and the test with planted profiles.

## How far this has been checked

Nobody outside has reviewed it. Claude Code wrote a second program from [RULES.md](RULES.md), without first reading the script. It gave the same candidate sets and 85 of 87 pair cords, but different profiles and p values. The cause is two rules that are in the frozen script and missing from RULES.md:

- a set is used in a profile only if at least six of places 2 to 9 are whole and at least one of them carries a number;
- a khipu needs at least three such sets.

So the **Sets** column above counts sets found, not sets used. The profile rests on 12 sets, not 16 (8 from KH0049, 4 from KH0461). UR1140 uses 17 and UR1136 14.

With the two rules added, the second program matched every profile value in the KH0049 and KH0461 row and the UR1140, UR1136 and HP056 rows, and gave p = 0.11 for all places shuffled and 0.039 with the pair kept. The ordinary-sets comparison, where its list of khipus was partly taken from the script, gave 0.17. Without the six-cord rule the score is +0.34 and the four p values are about 0.08, 0.02, 0.15 and 0.02. Two comparisons still fail once any one khipu may be left out, and the answer does not change.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/nine-place-form/form.py
```

It takes about a minute. The stages are `layout`, `power`, `test` and `seen`. [FROZEN.sha256](FROZEN.sha256) holds the checksums of the rules and the script from before `test` was run. The test was run once.
