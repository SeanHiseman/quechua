# Rules: which khipus have groups of totals marked by colour?

Written 1 January 2027 by Claude Code, before the search was run on any khipu other than UR197, UR1149, AS156 and UR1120.

On UR197 one group holds the column totals of seven others ([ur197-reading](../ur197-reading/README.md)). The groups differ in size, so only colour and order show which cords belong together. An earlier search by position missed it. This one lines the cords up by colour.

## The search

- Groups of four cords or more, one khipu per family.
- **Columns** come from colour and order alone, never from numbers. I start from the group that lines up best with all others of like size (up to 30 groups before and after) and line up every group with it. Cords may be missing or extra. The search runs twice, once with neighbouring cords allowed to swap places cheaply and once not at all. The better score counts.
- **A group of totals:** its numbers of 10 or more are compared with the column sums of a run of two to 30 neighbouring groups. The run starts up to three groups away, on either side. A sum needs at least two numbers. It is taken with and without side cords. Lost numbers count as nothing.
- **Score:** at least three columns must be exact. Each adds more the rarer it is by chance (-log10 of its chance). Each number tested costs 0.3.

## Luck and limit

The whole search is repeated 300 times with false totals, in two ways: every total replaced by a number like it (up to 1.3 times larger or smaller, with as many zeros at the end), or compared with the wrong columns. The limit is the score that **luck reaches on one khipu in two whole searches**, in the harder of the two ways. It is 1.13.

**A khipu above the limit is a find.** Each find may still be chance: half a false find is expected in all.

UR197 raised the question and is not counted. Finds on khipus whose rows of totals are known already ([total-rows](../total-rows/README.md)) show that the search works. Only the others are new leads. I will look at each and say which hold up when read.

## Checks while building

- UR197: score 2.1, four columns (40, 570, 650, 768). The second half is not found, because too few of its columns are exact.
- UR1120 (20.8) and UR1149 (7.9), known from the Aschers, are found.
- AS156 cannot be found: its groups have two cords.

I changed the way columns are lined up six times, until UR197 came out nearly as by eye. So the search is fitted to UR197.

## Power

On 129 khipus there is room to plant false totals: one group gets the column sums of the three to seven groups after it.

| Columns that add up | Found |
|---|---|
| all | 70 of 129 (54%) |
| 75% | 54 (42%) |
| 50% | 32 (25%) |
| 30% | 11 (9%) |

So the search misses about half of the perfect cases and most of the damaged ones. **A khipu without a find is "cannot tell", not "no totals".**

The planted columns were set with the same way of lining up that the search uses, so the true power is lower.
