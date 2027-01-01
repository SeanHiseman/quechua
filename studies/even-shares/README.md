# Which khipus share a total out as evenly as whole numbers allow?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](shares.py) · [Reproduce](#reproduce)

**Sharing out evenly is probably a wider habit, and two khipus show it clearly.** UR190 splits round totals among three cords, section after section. HP037 is built from thirds of 400 and its multiples. I found no earlier mention of either.

Marcia and Robert Ascher described the operation on AS156, AS161 and AS066: 100 in six parts, for example, is written 16, 16, 17, 17, 17, 17. Those three set the rule here and stay out of the count.

## The blind test

I looked for three or more neighbouring cords that differ by at most 1, on 77 other khipus (142 cases).

| The sum of the cords is | Found | Luck alone | p |
|---|---:|---:|---:|
| A full ten | 18 | 10.6 | 0.019 |
| A number recorded elsewhere on the khipu | 33 | 33.9 | 0.64 |

The first test passes its limit of 0.025, and its second check too (p = 0.045, with all cases of a khipu moved together). It is a modest result: about 8 of the 18 may be true shares, and the test cannot say which. No khipu passes alone. UR190 comes closest, with three cases (p = 0.006).

## UR190: a total split three ways

UR190 comes from Huaca Pérez, Lima. It repeats a section of up to 36 cords. After ten small cords (six in the first two sections) come three, two, three and two cords. `~` marks a broken cord.

| Section starts at | First three | Sum | Second three | Sum |
|---|---|---:|---|---:|
| p26 | 43, 33, 34~ | 110 | 43, 43, 24 | 110 |
| p128 | 34~, 33, 33~ | 100 | 46, 47, 47 | 140 |
| p160 | 40, 33~, 23 | 96 | 47~, 46, 47~ | 140 |
| p194 | 33, 33~, 34 | 100 | 23, 23, 24 | 70 |
| p229 | 34, 33, 33 | 100 | 44~, 43~, 23~ | 110 |
| p265 | 33, 34~, 33 | 100 | 23~, 24~, 23~ | 70 |
| p301 | 33, 33, 14 | 80 | 0~, 33, 34 | 67 |
| p337 | 24, 37, 39 | 100 | 27, 28, 29~ | 84 |
| p365 | 21, 21~, 20 | 62 | 30, 40, 30~ | 100 |

- **14 of 18 sums are full tens.** Exchanging numbers between sections in the same place gives 3.6 on average (p = 0.00005).
- **All six threes without a broken cord give a full ten.** All four misses contain a broken cord. In the seventh section the empty broken cord would need 33, which makes 100.
- **Eight are as even as possible:** 100 as 33, 33, 34; 140 as 46, 47, 47; 70 as 23, 23, 24. The rest are uneven but still add up to a round total.
- The pairs between them (15 and 15, 20 and 20, 25 and 25) are mostly halves.

I chose these places after seeing the numbers. So I tried three neighbours at every place from the ninth cord to the nineteenth. The two chosen places give 7 of 9 each. The other nine give 0 to 2 of 9, except the last, which gives 3 of 7.

## HP037: thirds of 400

HP037 comes from Huacho. It has 16 whole main cords of 100 or more that are not full tens. **Fifteen are multiples of a third of 400 (133⅓), in whole numbers:**

| Times 133⅓ | Exact | On the cords |
|---:|---:|---|
| 1 | 133.3 | 133 four times, 134 twice |
| 2 | 266.7 | 266 three times, 267 once |
| 5 | 666.7 | 666 twice, 667 twice |
| 10 | 1,333.3 | 1,334 once |

The sixteenth is 1,434, which is 1,334 + 100. No other total from 300 to 1,000 fits as many. Some neighbours give the whole again: 133 + 267 = 400, and 666 + 667 + 667 = 2,000. The next four cords are 500, 500, 300 (broken) and 500. If the broken one held 500, they would be 2,000 in four parts beside 2,000 in three.

## What this means

These cords record the result of a calculation: a round amount divided by three, with the remainder placed on one or two cords. That tells us what was done with the numbers, not what they counted. It also confirms the warning from [round-places](../round-places/README.md): an uneven number such as 667 need not be a count.

## Limits and changes

- The test on the 77 khipus was fixed beforehand. The readings of UR190 and HP037 came afterwards.
- My first version of the test was too weak, and I replaced it before looking at any hits (see the rules). In the last note I wrote that a full ten comes up by luck one time in ten. That is roughly right for the new version, but was wrong for the first.
- Many of the 18 hits are small, such as 6, 7, 7 = 20, and may be luck. UR1141 (nine cords, 200) is doubtful: it is cut from a column of ten that adds up to 220.
- A scan for endings 33, 34, 66 and 67 also puts HP055, UR1084, UR055 and UR199 high. HP055 and UR1084 are copies that repeat constant columns, so they prove little. *Corrected the same day:* UR055 has no decimal numbers, and UR199 counts in steps of 11, so neither is a case of thirds ([shared-blocks](../shared-blocks/README.md)).
- I searched the reports and notes in this repository and made two web searches, not the full literature.

## Best next step

Read UR190 as a whole. Its sections have the same 36 places, so each place can be compared over nine sections. The questions: do the ten small cords explain which totals (70, 100, 110, 140) are shared out, and do the last sixteen repeat the division? The rules can be fixed on the first five sections and tested on the last four.

*Done: [the blocks hold, what sets the totals stays open](../ur190-sections/README.md).*

## Correction

The script that loads the cords had missed 12 of 26 Incahuasi khipus whose cords are listed in the wrong order ([details](../turned-pieces/README.md#a-fault-in-our-data)). I fixed it on 31 December 2026 and ran the test again. Before, it was 74 khipus and 139 cases, with p = 0.016 and 0.63, and 0.043 for the second check. No conclusion changes.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/even-shares/shares.py outline known power test after
```

It takes under half a minute. `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: Ascher databook notes for AS066, AS156 and AS161, as copied in [*What the khipus add up to*](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6); Khipu Field Guide entries for [UR190](https://www.khipufieldguide.com/catalog/KH0428.html) and [HP037](https://www.khipufieldguide.com/catalog/KH0567.html).
