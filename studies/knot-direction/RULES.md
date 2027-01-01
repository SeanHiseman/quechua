# Rules: does a change of knot direction mark a new part?

Written 31 December 2026 by Claude Code, before any of the four signs was looked at.

On [HP037](../hp037-reading/README.md) every knot up to cord 17 is tied S and every knot from cord 18 on is tied Z. Both parts begin with 134 and 133, and the knots sit lower on the cords in the second part. HP037 set the question and stays out.

## What is compared

- **A change:** three main cords in a row with knots tied one way, then three tied the other way. Cords without a clear direction are passed over. Simple knots or long knots are used, whichever changes more often on that khipu.
- **Other places:** all places on the same khipu with the same direction three cords before and three after. Places between groups are compared only with places between groups, and places inside groups only with places inside groups. This matters because direction is already known to stay the same within groups.

## Four signs

| | At a change, more than at other places |
|---|---|
| 1. wider gap | the space between the groups on the main cord is wider |
| 2. other colours | the five cords before and the five after share fewer colours |
| 3. opening returns | the five cords after share more colours and numbers with the first five cords of the khipu |
| 4. knots at another height | knots of the same decimal place sit at another distance from the main cord |

Luck: the changes are dealt out anew among the places of the same kind on the same khipu, 4,000 times. All khipus are added up, each on its own scale. One khipu per family of copies.

**Pass:** p < 0.05 after Holm correction for four tests. Single khipus: Benjamini-Hochberg at 5%.

## How I will read it

- **2 or 3 pass:** the change goes with a change in content. It marks a part.
- **Only 4 passes:** the change goes with the way of working. That points to another hand or another sitting, not to a sign for the reader. It also shows that the change is on the khipu and not a slip of the person who recorded it.
- **None passes:** no sign of either, as far as the power reaches.

## Data and power

| Sign | Khipus | Changes | Places | Found if 25% have it | 50% | All |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 11 | 67 | 2 of 60 | 10 | 38 |
| 2 | 28 | 52 | 1,033 | 14 | 37 | 60 |
| 3 | 28 | 56 | 1,028 | 12 | 38 | 60 |
| 4 | 26 | 52 | 1,024 | 10 | 42 | 60 |

"Have it" means that the changes fall on places in the upper half for that sign. The first test can hardly tell anything.

## Already seen

- Reports 03 and 06 of *What the khipus add up to*: direction stays the same within groups and runs in blocks on 23 khipus; it does not mark the start of a group; there are weak signs of sections longer than a group. They leave open whether this is a section, a second hand or a second sitting.
- On AS031 and UR1104 the direction changes once between groups, on HP056 once inside a group.
- Two earlier versions of this script compared whole groups. They kept only 5 and 11 khipus, and I dropped them after seeing the counts and the power, not the results.
