# Rules: do unusually long cords hold sums of other cords?

Written 1 January 2027 by Claude Code, before any sum on a long cord was looked at, except on AS156.

On AS156 the totals hang on much longer cords than the entries ([total-rows](../total-rows/README.md)). Are there other khipus like it?

## Definitions

- **Long cord:** unbroken, at least 1.25 times the median length of its khipu. Khipus where more than 15% of the cords are that long are left out, and so are khipus with fewer than 20 measured cords. One khipu per family.
- **Sum:** the number on the cord, 10 or more, is exactly the sum of two or more other numbers that end at a natural border:
  - the rest of its own group, or the whole group before or after it;
  - one of the two nearest sections on each side. A section ends at a long cord, at a marker (a group of one cord, unless such groups are common on the khipu) or at the end of the khipu.

  Added up are all cords, or only those of its own colour, or, in sections, every n-th cord if its own group has n cords. If one of the cords has no known number, that sum is not used.
- **Chance:** how many numbers like it would also hit one of these sums. Like it means up to 1.3 times larger or smaller, with as many zeros at the end.

447 long cords on 136 khipus can be tested. AS156 stays out, because it raised the question.

## Counted test

Do long cords hit more sums above chance than other cords of the same khipu? Each khipu counts once. Luck: on each khipu the long cords are moved along the row of cords together, keeping their order, 2,000 times.

**Pass:** p < 0.05.

## Search for single khipus

For each khipu: the chance of as many hits on its long cords. If its ordinary cords hit more often than chance, the chance is raised as much. Khipus that pass Benjamini-Hochberg at 5% are called finds and are read. Others are not, whatever they look like.

## Shown but not counted

- The test without the 11 khipus whose rows of totals are known.
- Long cords against ordinary cords with numbers of like size. If long cords only hold sums because they hold larger numbers, this shows it.

## Check on known sums

- AS156: 4 of 7 long cords hold sums, where chance gives 1.0 (p = 0.003). Of its 54 ordinary cords none does, where chance gives 1.7.
- Single sums named by the Aschers are found on AS159, AS174 and UR1152. Those which they call inexact, or had to correct, are missed.

## Power

On some khipus, half of the long cords get a sum that they could hold. 60 runs each.

| Khipus with such long cords | none | 5% | 10% | 20% |
|---|---:|---:|---:|---:|
| Found | 1 | 32 | 48 | 60 |

If nothing is found, a few single khipus like AS156 are still possible.

## Changed while building, before any result

The first version allowed sums of any run of cords. On AS156 it found 3 of 7, where chance gave 2.7, because running sums of small numbers pass through almost every value. I replaced it with sums that end at natural borders. So the definitions are fitted to AS156, which is not in the test.

## Already seen

- Rows of totals on 11 of the khipus, and how their cord length ranks.
- Length and sums on AS156.
