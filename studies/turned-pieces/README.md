# Which other pieces were recorded back to front?

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](turned.py) · [Reproduce](#reproduce)

**One more loose piece: fragment 1 of UR263, from Incahuasi.** Its cords run the opposite way from the rest of that khipu. The catalogue note already suspected this from how the cords are tied, and the colours and numbers now support it. Two other passages, on QU013 and UR087, also run against their neighbours. Nothing shows that those are loose, so they may have been made that way.

| Passage | What runs the other way | Evidence | Reading |
|---|---|---|---|
| **UR263, fragment 1** | Colours and largest numbers within its clusters | Colours run against the other fragments in 20 clusters and with them in 6 (p = 0.010) | Recorded back to front |
| **QU013, p286 to p317** | Eight groups of four | Passed the sealed test (corrected p = 0.034) | Mirrored, probably as made |
| **UR087, p1 to p27** | The first four rows of six | Largest number third in 4 of 4 rows, and fourth in 42 of 44 later rows | Other column order; reason unknown |

No other piece passed. For 55 others the test cannot tell, because the khipu has no steady column order or too few groups.

## UR263

The khipu was dug up as three fragments. Fragment 1 is tied V and the other two R. In fragment 1 the largest number leans to the first cord of a cluster (12 against 6, p = 0.02). In the others it leans to the last (8 against 3, p = 0.02). The brown KB cords do the same: early in fragment 1, late in the others.

So fragment 1 should be read from its last cord to its first. Many cords are broken, and I found no sums that would show how the three pieces join. This check was added after the main test, which could not judge UR263's small clusters, and after I had looked at the listing. The direction was predicted by the catalogue note.

## QU013

| Part | Tied | Column order |
|---|---|---|
| p140 to p183, eleven groups | V | BS small, PG small, MB, **YB large** |
| p286 to p317, eight groups | R | **YB large**, BS, GG small, MB:LK mostly broken |

Turned round, the second table also ends with the large YB cords. But all eight groups share one layout, so this is closer to one observation than to eight, and the p-value flatters it. The columns are not the same in the two tables. I found no note of a break here.

*Added on 1 January 2027:* the main cord changes colour after cord 185, and near there the tying and the height of the knots change too. So the second part may be [another khipu, joined on the other way round](../knot-height/README.md#qu013-is-probably-two-khipus-joined).

## UR087

This is one of the Santa khipus with running accounts. In the first four rows the large number hangs third instead of fourth. A brown side cord (AB:MB), which later hangs on the third cord, hangs on the fourth in row 1.

- As recorded, the account rules fail in all eight checks from these rows to the rows four further on, by 1 to 11 and mostly by 8 or more.
- In the usual column order, three of the eight are exact and four miss by 1 or 2. In later rows about 60% are exact.
- So the running account seems to begin in row 1, not in row 5.

Turning the rows round and swapping cords 3 and 4 fit about equally well. Row 3 has a second 10 that fits neither. The main cord has no recorded break here, so this is not a loose piece.

## Tying direction is no guide by itself

Of 30 pieces tied the rarer way, 3 fit clearly better turned round and 12 clearly better as recorded. The other 15 show no clear lean. Makers varied the tying without reversing the columns. UR114, whose first cords are partly loose, also fits better as recorded.

## A fault in our data

**The master table lists the cords of 26 Incahuasi khipus in the wrong order:** UR255, 256, 257, 258, 260, 261, 262, 263, 264, 265, 266, 267A, 267B, 268, 269, 270, 271, 272, 273A, 273B, 274A, 274B, 275, 277, 278 and 280. It runs through the first cord of every cluster, then every second cord, and so on. `khipu.db` has the right order, and this script uses it. At first I found only 14 of the 26, because the other 12 have markers or a top cord that made the two lists differ in length. I fixed this on 31 December 2026 and ran everything that uses this script again. No result here changes (QU013 had p = 0.037). [round-places](../round-places/README.md) does change. The Inkawasi studies here read `khipu.db` and are not affected. My own earlier studies compare cords within groups, and the faulty table shows almost no groups on these khipus, so they were left out. [recitation-search](../recitation-search/README.md) reads the order from the table and should be checked.

## Limits

- **The test misses most cases.** It found only 20% of ordinary groups that were turned on purpose, and 14% on khipus with a piece to test. "Not found" does not mean "recorded correctly".
- It needs repeated groups of four or more cords. Loose pieces on other khipus cannot be tested this way.
- UR123 stays open. Its catalogue note says that the mended section after cord 49 could have been reversed, but every group there has its own colour and nothing marks a direction.
- The UR263 and UR087 checks were added after the main results. The scan that turned up UR087 covered 1,772 groups.

## Best next step

Read UR263 again with fragment 1 reversed, using the order in `khipu.db`, and test whether its end joins either of the other two fragments. UR262 was wrapped together with it and can be tried as well.

*Done: [no join can be shown, but UR263 repeats one list](../ur263-list/README.md).*

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/turned-pieces/turned.py outline power test scan fragment ur087
```

It takes under a minute. `FROZEN.sha256` was saved before the test. The script matches it once the two blocks between `# >>> Added` and `# <<<` and the two stage names are taken out.

Sources: catalogue notes in `khipu.db`; [paracas-join](../paracas-join/README.md); Bonilla's P35 and P39 for the four-row accounts on UR087.
