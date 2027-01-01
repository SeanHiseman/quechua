# How does UR190 share out its amounts, section by section?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](sections.py) · [Reproduce](#reproduce)

**On UR190 the number of shares belongs to the place, and the amount changes.** Every long section has the same blocks of cords: 3, 2, 3, 2, 4, 4, 4 and 4. In most blocks one amount is dealt out as evenly as whole numbers allow. What decides the amount I could not find. The two khipus stored next to it do not work this way.

[The last study](../even-shares/README.md) found the blocks of three. This one reads the rest of the section.

## The sections

`~` marks a broken cord, a dot a missing one. **Bold** blocks are dealt out evenly: their cords differ by at most 1.

| Section | 1–4 | 5–10 | 11–13 | 14–15 | 16–18 | 19–20 | 21–24 | 25–28 | 29–32 | 33–36 |
|---|---|---|---|---|---|---|---|---|---|---|
| p26 | . | 10 10 5 5 5 5 | 43 33 34~ | 25~ 15~ | 43 43 24 | 33 26~ | **1 1 1 1** | . | . | . |
| p128 | . | 10 5 10 5 5 5~ | **34~ 33 33~** | **25~ 25~** | **46 47 47** | **25 25** | **1 1 0 0** | **1 1 1 1** | 0 0 0~ 0~ | 0~ 0~ 0~ 0~ |
| p160 | 10 10~ 10~ 20 | 10 20 20 10 10 10 | 40 33~ 23 | **14 15~** | **47~ 46 47~** | **15 15** | **1 1 1 1** | **20 20 20 20** | 0 0~ 7~ 7 | 10~ 0~ . . |
| p194 | 10 10 10 10~ | 20 10 10 5 5 5 | **33 33~ 34** | **15~ 15** | **23 23 24** | 20~ 15 | **1 1 1 0** | **3 3 2 2** | **2 2 2 1** | 3 3 0~ . |
| p229 | 10 10 10~ 10 | 10 10 5 5 5 5 | **34 33 33** | **15 15** | 44~ 43~ 23~ | **3 2~** | **1 1 1 0** | **1 1 1 2** | **2 2 2 2** | 10 4 4 2 |
| p265 | 5~ 3~ 3 9~ | 2 2 2 2 1 1 | **33 34~ 33** | **15~ 14~** | **23~ 24~ 23~** | 25 15 | **1 1 0 0** | **0 1 1 1** | **2 2 2 1** | 10 12 6 6 |
| p301 | 5~ 11~ 5~ 1 | 1 1 1 1 5 5 | 33 33 14 | **15 15** | 0~ 33 34 | **5 5** | **1 1 0 0** | **2 2 2 1** | 10 10 3 2 | 10 4 2 0 |
| p337 | 0 2 2 3 | 0~ 0 1 1 1 0 | 24 37 39 | **20 20** | 27 28 29~ | 10 20 | 20 10 10 30 | 10 15 0~ 0 | . | . |
| p365 | 5 6 5 8 | 3 3 3 3 3 2 | **21 21~ 20** | **20 20** | 30 40 30~ | 10 20 | 0 0 7 8 | 30 42 42 42 | 42 42 46 . | . |

From place 11 on, 37 of 61 blocks that are complete and not empty are even. The last two sections differ: only 3 of 12 there, and larger numbers at the end.

**The blocks can be seen on the cords too.** Colours change at many of the borders. Gary Urton's notes say that some equal cords are physically tied together, for example the four 5s in the first two sections of the table. In the second of these the two 10s beside them hang free. So 20 seems to be dealt out twice: once to two cords and once to four.

## Tests

| Question | Result |
|---|---|
| Do the borders read from the first five sections hold in the last four? | **Yes.** 13 even blocks. The same block sizes in 420 orders give 7.9 on average and never more than 13 (p = 0.010) |
| Do the small cords (1–10) set the shared totals in 11–13 and 16–18? | **Cannot tell** (p = 0.42). Nine sections would show only a very strong link |
| Do UR191 and UR192 mark a shared three with two side cords, as UR190 does? | **No.** 0 of 3 predictions |

The third test was blind. On UR190 the first two cords of place 11–13 carry side cords. I predicted that the cords marked this way on UR191 and UR192 also add up to a full ten. They give 121 + 3 + 7 = 131, 36 + 45 + 70 = 151 and 17 (broken) + 51 + 40 = 108. So the mark belongs to UR190 and is not a shared sign, even among khipus from the same place.

The first test is not blind, because I had seen all of UR190's numbers before.

Among all other pairs of blocks, places 1–4 and 5–10 rise and fall together most closely (rank correlation 0.99 over seven sections). After correction for 35 pairs this misses the limit (p = 0.066).

## What this means

A block works like a fixed list of two, three or four receiving cords. Each section brings a new amount for each list, and the maker divides it. The khipu shows the dividing. It does not say who or what the cords stand for.

## Limits

- One khipu, and 22 of the 61 blocks have a broken cord. Broken cords were used as read.
- Small blocks such as 1, 1, 1, 0 are even by nature and prove little on their own. The round totals in places 11–13 and 16–18 are the stronger evidence for dividing.
- Before p128 much of the khipu is damaged. Only one section there could be used.
- UR192 has something else: numbers that rise along the cord, 10, 12, 12, 16, 19, 25, 37, 43, 53, 70 (one broken cord left out), and then 5, 7, 8, 9, 11, 13. I noticed this in passing and have not tested it.

## Best next step

Look at UR055 and UR199. In [the last study](../even-shares/README.md) a scan put both high for endings such as 33, 34, 66 and 67, the mark of a hundred divided by three. I have not looked at them yet. First rule out the simple reason, one number repeated in a column. Then test whether neighbouring cords add back up to round totals, with the rule taken from UR190 and HP037.

*Done: [neither is a case of thirds, but UR199 shares out round totals down its columns](../shared-blocks/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/ur190-sections/sections.py train test
```

It takes a few seconds. `FROZEN.sha256` was saved before the test, and the script has not changed since.

Sources: cord tables for UR190, UR191 and UR192 in `data/maestro_cuerdas.csv`; Urton's notes to UR190 (KH0428) in `data/khipu.db`.
