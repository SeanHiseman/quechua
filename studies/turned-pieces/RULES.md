# Rules: which pieces were recorded back to front?

Written 31 December 2026 by Claude Code, before any piece was compared with its neighbours.

## Already seen

- UR118 p2 to p7 is such a piece ([paracas-join](../paracas-join/README.md)). It started this search and is left out of it.
- Catalogue notes on loose, broken and mended pieces. Two raise the question themselves. UR123: the section after cord 49 "could have been reversed". UR263: the order of fragment 1 "should be reversed".
- Which cords are tied the rarer way (R or V) on each khipu, group sizes and positions. Not the colours or numbers of the pieces.
- How well ordinary groups keep their column order, and the power below.

## Data

- Main cords of 689 khipus from the master table. In 14 Incahuasi khipus the table lists the cords in a wrong order. The script takes their order from `khipu.db`.

## Pieces

- **Noted:** UR123 p52 to p61, UR263 fragment 1, UR113 p1 to p24, UR114 p2 to p19, AS206 p26 to p30, AS072 p24 to p27.
- **Tied the rarer way:** neighbouring whole groups of four or more cords, at least 90% tied the way that is rarer on that khipu.

## Score

Each group is compared with the other ordinary groups on its khipu, as recorded and turned round. The score adds three differences, each turned minus recorded: colours in the same order (longest common sequence), rank correlation of numbers in groups of the same size, and which cords have side cords. Above 0 means that it fits better turned round. Broken cords have no number.

A khipu counts if it has five or more ordinary groups of four or more cords, and at least 75% of them fit better as recorded. On the others the answer is "cannot tell".

## Luck and reading

- p is the share of runs of ordinary groups of the same length, on all usable khipus, that score as high. Holm's correction covers all tested pieces.
- **Back to front:** corrected p below 0.05, score above 0, and higher than every such run on its own khipu.
- A piece tied the rarer way may have been *made* in the opposite order. Only for a piece that is loose or mended can the *recording* be blamed.
- Power is measured by turning ordinary groups round on purpose.
- Descriptive only, no verdict: UR123, UR263 and UR113 if the main test cannot tell, a scan of ordinary groups, and pieces with their own catalogue number (A, B, C) against their siblings.
