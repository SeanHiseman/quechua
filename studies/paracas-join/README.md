# Two Paracas khipus read on as one

Exploratory research note · 31 December 2026 · Claude Code · [Rules](RULES.md) · [Test](join.py) · [Reproduce](#reproduce)

**The account on UR119 (KH0359) continues on UR118 (KH0358).** The link is a broken-off group of six cords, catalogued as the start of UR118 in back-to-front order. Turned round, it takes over what UR119's last group hands on, with one miss of 1.

| Rule (first cord = 1) | UR119's last group sends | The loose group receives | Miss |
|---|---:|---:|---:|
| Cords 2 + 3 go to the next 2 and its side cords | 35 + 53 = 88 | 53 + 5 + 29 = 87 | 1 |
| Cords 4 + 5 go to the next 4 and its side cords | 178 + 36 = 214 | 192 + 22 = 214 | 0 |
| Cord 6 goes to the next 5 | 49 | 49 | 0 |

The other side fits too. The loose group's last cord is 46, and so is the matching cord in the next group on UR118.

## The passage across the break

Side cords are in brackets, `x` is broken off. All five groups are white, or light brown in the last case, and start with 13.

| Piece | Cords | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| UR119 | p161–p166 | 13 | 97 [14 x] | 47 [x 7 5] | 229 [5] | 34 | 36 | | |
| UR119, loose | p168–p173 | 13 | 35 [109] | 53 [x 3 3 8] | 178 [81 x] | 36 | 49 | | |
| UR118, loose | p7–p2 | 13 | 53 [5 29] | 49 [3 9] | 192 [22] | 49 | 46 | | |
| UR118 | p9–p16 | 13 | 51 [5 1 x 22] | 48 | 22 [x x 2] | 126 [50] | 48 [1] | 46 | 24 |
| UR118 | p18–p23 | 13 | 91 [31] | 61 [1x 2 7x] | 204 [15 2x] | 24 | 56 | | |

UR119's last group is loose as well. Its place is supported by the group before it: the misses are 0, 4 and 0, and one side cord on the row that is 4 short is broken off.

Two balances are carried forward, and the last cord of each group returns as the cord before the last: 36, 49, 46, 24. In the step from six cords to eight, only that last cord fits. The two balances do not.

## How sure

- **Luck:** none of 1,266 unrelated pairs of groups on these khipus fits as well (p = 0.0008, or 0.008 after counting the ten ways to join the ends). Among the 278 pairs with the same first cord, also none (p = 0.004, or 0.036). Of all 37 groups that can be tested, UR119's last one is the best match for the loose group, by a wide margin.
- **Even true neighbours seldom fit this well:** 1 of 29.
- **The second side:** a last cord equals the matching cord in the next group in 18 of 42 other neighbouring pairs, but in 2% of unrelated pairs.
- **The museum agrees:** its old [catalogue card](https://samlingar.varldskulturmuseet.se/object/1395620) calls 1931.37.2 a to c a "quipu in three parts". The third part, UR125, has groups of four cords, so these rules cannot test it.
- **Direction of tying:** the loose group is recorded with attachment R and its neighbours with V, as expected if it was recorded from the other side.

This passes the rules. They were written **after** I had seen the match and before I measured its luck, so this is weaker than a prediction.

## What could overturn it

- **One cord.** The match needs 192 on UR118 p4. The master table has 102, and with 102 the join does not pass (p = 0.11). The knots favour 192: a single knot at 3.5 cm stands apart above nine at 10 cm, at the height of the hundreds on other cords. The Khipu Field Guide made the same correction on 13 November 2025.
- **One cord or two volumes.** The sums show a continuing account. They cannot show that the main cord was once a single piece. The catalogue gives the two main cords different colours, though it says that part of UR118's is missing.

## What it changes

- The joined record has **46 groups** in a row. Its start is still broken.
- The first cords now run 19 ×4, 25 ×3, 19 ×10, 31, **13 ×10**, 2, then 16 to the end (one is broken). The run of 13 is split over the pieces: six on UR119, one loose and three on UR118. All ten of those groups have an empty top cord. I noticed this afterwards and have not tested it.
- Paracas counts as one khipu, not two, when results are counted by khipu.
- No other six-cord group on these khipus fits clearly better back to front.
- UR118's last eight cords (234, 215, 456, 375, 375, 168, 1957, 59) remain unread.

## Best next step

**Compare the broken ends of the main cord:** UR119's right end, the loose piece p2 to p7, and UR118's left end. Matching plies and colours would settle whether it was one cord. A close look at p4 would settle the 192.

With the data alone, look for other loose pieces recorded back to front. Bonilla's test P305 joined the Santa and Paracas khipus end to end and found nothing here, because it took UR118's loose group in catalogue order.

*Done: [one more loose piece, on UR263](../turned-pieces/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/paracas-join/join.py luck after
```

It takes a few seconds. `FROZEN.sha256` covers the rules and the script before the block marked `# >>> Added` (and its stage name). The corrected 192 is set in the script.

Sources: [paracas-fields](../paracas-fields/README.md), which first suggested reading p7 to p2 back to front; Bonilla's `p192_dos_lecturas.txt` and P305; catalogue pages for [UR118](https://www.khipufieldguide.com/catalog/KH0358.html) and [UR119](https://www.khipufieldguide.com/catalog/KH0359.html); museum [object record](https://samlingar.varldskulturmuseet.se/object/96582).
