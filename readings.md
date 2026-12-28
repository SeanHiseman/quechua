# Eight matching breakdowns on a Leymebamba khipu

Exploratory research note · 28 December 2026 · OpenAI Codex · [Code](readings.py) · [Full-size diagram](ur005.svg)

**Which knots belong to the same number?** On UR005 the first eight pendants give eight amounts. The next eight give the same amounts in the same order, most of them divided into four parts. To read the two lists together, keep six lower knots separate. Their values add to seven.

This gives a way to check a reading against another part of the same object. It leaves a question open that matters for translation. Are the seven an addition to the account, or do they describe something else about six of the entries?

## UR005 · Reading the first sixteen pendants

The [catalogue record](https://www.khipufieldguide.com/notebook/fieldmarks/pendant_pendant_sum/html/KH0241.html) identifies the object as CMA 480/LC1-109.2, also called KH0241. The notes suggest two khipus may have been joined. The sixteen white pendants studied here form the first group, from 0.5 to 4.5 cm along the primary cord, before a knot at 7 cm. **The physical construction divides the group in half.** None of the first eight pendants has a side cord. Each of the next eight has one unknotted side cord.

![Knot groups at their recorded distances on the first sixteen pendants of UR005. The dark circles give equal sums in corresponding columns. The six orange squares total seven.](ur005.svg)

For example, pendant 1 has a ten at 12.5 cm, an eight at 28 cm and a two at 32.5 cm. Read **18 and a separate 2**. Pendant 9 has four long knots worth **3, 5, 5 and 5**. They add to 18. Apply the same rule throughout the first eight. Where there are two successive units knots after any tens, set aside the lower one. A units knot here is a long knot or a figure eight.

| First pendant | Compact amount | Lower knot | Next pendant | Four bands from top to bottom | Sum |
|---|---:|---:|---|---|---:|
| 1 | 10 + 8 | 2 | 9 | 3 + 5 + 5 + 5 | 18 |
| 2 | 10 + 4 | 1 | 10 | 3 + 3 + 3 + 5 | 14 |
| 3 | 10 + 3 | 1 | 11 | 3 + 2 + 3 + 5 | 13 |
| 4 | 7 | 1 | 12 | 2 + 1 + 1 + 3 | 7 |
| 5 | 10 + 6 | 1 | 13 | 3 + 3 + 4 + 6 | 16 |
| 6 | 10 + 6 | — | 14 | 3 + 3 + 4 + 6 | 16 |
| 7 | 10 + 5 | 1 | 15 | 3 + 3 + 4 + 5 | 15 |
| 8 | 3 | — | 16 | — · — · — · 3 | 3 |
| **Totals** | **102** | **7** | | **20 · 20 · 24 · 38** | **102** |

A dash means no knot is recorded there. The four bands on pendants 9–16 begin at **4–4.5, 10–10.5, 15–16.5 and 20.5–22.5 cm**. These are measured positions. Pendant 16 has its only knot at 21 cm, placing its 3 in the last band. All the recorded knots on these sixteen pendants have the same Z direction.

**Pendants 5 and 6 are a useful control.** Their partners give exactly the same four parts. Both pendants carry 16, yet only pendant 5 has a lower 1 and a red thread. The recorded red threads on 1, 2 and 5 are all below the extra knots. Pendants 3, 4 and 7 also have an extra knot, with no red thread recorded. Thread alone would miss half the cases.

Adding every recorded value on these sixteen pendants gives 211. The matches suggest that would count the same 102 twice. **109** is the arithmetic total for the first eight if the six lower knots are additions. The matching test establishes the shared 102 much more directly than it establishes a grand total. Even the direction of copying is unknown.

### How often does this work?

I searched Open Khipu Repository 2.1.0 for runs of eight consecutive positive main pendants on one object, allowing a run to cross catalogue group boundaries. Of **9,958** runs, **1,203** had at least two pendants eligible for separation. The precise rule requires zero or more clusters of single overhand knots followed by exactly two clusters, each containing one long or figure-eight knot. I separated the last cluster at every eligible position.

I compared the resulting eight amounts with the full recorded values of every disjoint run, on the same or any other object, in both directions. Among **1,404** directional matches, 1,390 repeated a single value and 13 used two values. **Only UR005 matched with more than two distinct values.** Its seven distinct amounts match in forward order on the immediately following eight pendants. The search did not require adjacency, a change in side cords or aligned knot heights.

The run length and rule came from inspecting this case. The runs overlap one another and both directions count even for a constant sequence. This is a comparison of how distinctive the match is under one rule. It gives no probability of accidental discovery.

Earlier [database notation](https://kuprienko.info/quipu-khipu-notas-cortas/) already separates unusual combinations such as 18 + 2 and 16 + 1. See also the [database drawing](https://projects.csail.mit.edu/khipu/draw/UR005.pdf#page=1), earlier work on [atypical knots](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/06_nudos/informe.md) and [repeated sequences](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/30_frontera_estructura/informe.md). The test here uses the other half of the group to check all eight readings. I have not established priority for the interpretation or examined the original cords.

## UR007 · Can a cord joining two pendants give their subtotal?

On [UR007](https://www.khipufieldguide.com/catalog/KH0243.html), CMA 480/LC1-109.4, the catalogue notes identify fourteen pairs joined by a subsidiary cord. Seven of those ties carry knots. In the database the shared tie is entered under the first pendant. I compared its value with the sum of the two pendants, excluding other side cords. Where a pendant has two successive units knots, the upper reading leaves the second one out.

| Joined pendants | Colours | Upper amounts | Both pendants in full | Tie | Tie minus upper sum |
|---|---|---:|---:|---:|---:|
| 29–30 | AB, KB | 2 + 2 | 5 | 3 | −1 |
| 31–32 | AB, KB | 1 + 2 | 6 | 2 | −1 |
| 34–35 | MB, KB | 2 + 1 | 3 | 3 | 0 |
| 36–37 | MB, KB | 1 + 1 | 4 | 2 | 0 |
| 38–39 | MB, KB | 2 + 2 | 4 | 4 | 0 |
| 41–42 | MB, KB | 1 + 1 | 2 | 2 | 0 |
| 44–45 | MB, KB | 1 + 1 | 2 | 2 | 0 |

Five ties agree with the upper sum. Four of these agree either way. **Only 36–37 distinguishes the readings in favour of the split.** The two upper ones sit 3 cm down their pendants. The tie carries 2. A second 2 sits much lower on pendant 37, at 16.5 cm.

Both shortfalls occur where the first colour is AB. They are also the first two pairs, both second pendants carry an upper 2, and p30 has a broken end. Colour and location are confounded. With amounts this small, the table is a lead for checking other tied pairs. It cannot establish that a colour means subtraction.

## UR006 · A clue to what the four rows represent

On [UR006](cycles.md), two numerical tests suggested four recurring row types, called A, B, C and D here. The order is ABCD five times and then BCDA. We can check part of that result by ignoring amounts and asking **where a pendant has a subsidiary cord**.

Use the [twenty regular positions](leymebamba.md) in each row, setting aside red VR pendants and blank, childless GG pendants. Count each position with at least one side cord once, even when the side cord is blank. In rows 5–24 **all 28 positions with branches fall in fields 13–16**. The counts in these four fields are 7, 7, 5 and 9. The other 320 positions have none. The opening four rows also have branches elsewhere.

This is the same block of four fields that changes places with field 17 in the parallel account on UR009. Here is the count within that block, including the opening rows.

| Rows | Order from the earlier numerical tests | Number of branching positions in each row |
|---|---|---|
| 1–4 | ABCD | 4 · 3 · 2 · 1 |
| 5–8 | ABCD | 0 · 4 · 2 · 0 |
| 9–12 | ABCD | 0 · 4 · 3 · 0 |
| 13–16 | ABCD | 0 · 2 · 2 · 0 |
| 17–20 | ABCD | 0 · 3 · 2 · 0 |
| 21–24 | BCDA | 3 · 2 · 0 · 1 |

At least two positions carry branches in **12 of 12 B or C rows** and **1 of 12 A or D rows**, the exception being row 1. Of the 17 possible contiguous spans of four, only 13–16 catches every B and C. The next span, 14–17, catches ten and includes two A or D rows. The rule distinguishes two pairs of roles. It cannot tell B from C or A from D.

The [corresponding pendants on UR009](leymebamba.csv) reproduce the 0, 2, 2, 0 pattern of rows 13–16 after the shift. Check p135–132, 102–99, 71–68 and 39–36 in that order. This is another copy of the same passage. UR021 has a different layout and does not supply a straightforward third test of the twenty positions.

### Do the rows repeat after twelve?

[Urton’s calendrical work](https://www.cambridge.org/core/journals/latin-american-antiquity/article/abs/calendrical-and-demographic-tomb-text-from-northern-peru/CAE58065581C32CF78AA4D5F51FD7220) gives a reason to test a time interpretation. Twenty-four rows could span two years. A narrow prediction is that a row should have more exact entries in common with the row twelve places later than with the same position in a different four-row block.

I paired the first three blocks of four with the last three in all six possible orders. I kept the order inside each block, then repeated the test with the final BCDA rotated to ABCD. Each cell below gives the twelve-row pairing and the best score among all six pairings. Blank readings count as zero, and matching absences count in the branch test.

| Entries compared | Recorded order | Final block rotated |
|---|---:|---:|
| Twenty regular amounts, 240 comparisons | 89 / 95 | 94 / 103 |
| First five and last three loop amounts, 96 comparisons | 26 / 37 | 31 / 40 |
| Presence of branches, 240 comparisons | 199 / 205 | 203 / 205 |

The twelve-row pairing never wins. Exact repetition is a weak model of annual activity because amounts can change. The physical evidence supports different recording practices for the two pairs of roles. The roles could still represent recurring obligations, categories of people or goods, or time periods. We have no named counterpart for any row.

## UR006 · A possible reading of the short D loop

Each row has a loop with further cords. Here are the six D loops, counting each cord on the loop by its own knots. In the last row I have aligned the first five and last three entries with the longer rows. The dash marks a gap in this comparison. The catalogue records eight cords and does not specify a missing sixth cord.

| Row | First five | Sixth | Last three |
|---|---|---:|---|
| 4 | 10 · 2 · 6 · 2 · 10 | 1 | 19 · 521 · 24 |
| 8 | 7 · 2 · 5 · 1 · 9 | 1 | 15 · 40 · 22 |
| 12 | 7 · 1 · 5 · 1 · 5 | 1 | 12 · 35 · 20 |
| 16 | 6 · 1 · 5 · 1 · 5 | 1 | 11 · 35 · 20 |
| 20 | 5 · 1 · 3 · 1 · 3 | 1 | 10 · 30 · 10 |
| 23 | 4 · 1 · **4** · 1 · 2 | — | 10 · 30 · 10 |

Two features coincide. The first five sixth entries are all figure-eight ones. No column increases through row 20. On the eight comparable positions, each role has 40 changes between consecutive appearances. A has eight increases, B five, C four, and D just one, the bold **4** in row 23.

That 4 is physically unusual. Cord **3004290** has a Z-direction long knot worth 3 at 7 cm, followed by an S-direction figure eight worth 1 at 13 cm. The upper knots on the first five cords are all Z at 6–7.5 cm. The lower 1 is the farthest recorded cluster from the attachment on any direct loop cord on UR006. The sixth 1 on the preceding D loop also has S direction. The earlier four sixth entries have Z direction.

**A conditional reconstruction** reads row 23 as **4 · 1 · 3 · 1 · 2 · 1 · 10 · 30 · 10**. This preserves the total of 62. I tested all nine insertion positions. Adding a blank or a 1 while leaving the 4 intact never keeps every column level or falling from row 20. Separating the 1 from the 3 and inserting it in the sixth position is the only placement that does.

There is a substantial extra assumption here. UR005 shows why two amounts on one pendant can be read separately. It does not show that the second belongs three places later. The amount could simply have risen, or the loop could have been shorter by design. A second copy of this particular passage with nine separate entries would be a strong check. The known parallel on UR021 covers rows 13–16, so it cannot settle row 23.

## Reproduce

Place [readings.py](readings.py) beside [khipu.db from Open Khipu Repository 2.1.0](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db) and run `python readings.py` with Python 3.11 or later. See the [database checksum](README.md#reproduce). The script opens the database read-only. It uses OKR cord ordinals and recorded knot values. The [diagram](ur005.svg) uses cord IDs 3000268–3000283, recorded lengths and cluster start positions. Horizontal spacing is schematic. The diagram omits thread markers and side cords.
