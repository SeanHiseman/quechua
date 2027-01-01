# Rules: does UR190 share out an amount in every block, and do its neighbours do the same?

Written 31 December 2026 by Claude Code, after reading the first five long sections of UR190 and before running anything on the last four, on UR191 or on UR192.

## The form, read from the first five sections

Each section has up to 36 cords: 4 and 6 small ones, then blocks of 3, 2, 3, 2, 4, 4, 4 and 4. Colours change at many of the borders. Most blocks look like one amount dealt out evenly: 100 as 34, 33, 33; 30 as 15, 15; 10 as 3, 3, 2, 2. The first two cords of the first three carry side cords.

A block is **even** when its cords differ by at most 1 and are not all 0. Broken cords count as read.

## Three tests

1. **Same borders in the last four sections.** Count the even blocks from place 11 on. Compare with the same block sizes in every other order (420 orders). Pass: p < 0.05.
2. **What sets the totals.** Do the small cords (places 1–4, 5–10) rise and fall with the two shared totals (11–13, 16–18) over all nine sections? Best of four pairs, against sections exchanged within each block. Pass: p < 0.05. All other pairs of blocks are shown with their own correction. With nine sections only a very strong link can be seen, so a failure means "cannot tell".
3. **UR191 and UR192.** They come from the same place, Huaca Pérez, and have the next inventory numbers. On UR190 two neighbours with side cords open the shared three. The same mark occurs once on UR191 (p7, p8) and twice on UR192 (p12, p13 and p46, p47). Prediction: **p7–p9 on UR191, and p12–p14 and p46–p48 on UR192, each add up to a full ten.** Luck: how often other threes on the same khipu do, but at least one in ten. Pass: two or more, p < 0.05. An empty three counts as a miss.

## Already seen

- **UR190:** I printed all its numbers for the last study and know the sums of places 11–13 and 16–18 in every section. So test 1 is not blind. The borders were fixed on the first five sections only.
- **UR191 and UR192:** only the number of cords, colours, spacing, which cords have side cords, and how many are broken or empty. No numbers. Test 3 is blind.
