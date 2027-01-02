# Rules for the number search

Written 29 December 2026 by Claude Code, before the real khipu values were searched.

**Question.** Does any khipu share a run of amounts with a Spanish account read from a khipu?

**Done before by others and in this repository.** *What the khipus add up to* searched 63 figures from 10 excerpts. The [Berlin study](../berlin-side-cords/README.md) and the [UR231 study](../ur231-recitations/README.md) searched all 72 texts for a few khipus, for strictly consecutive figures only. None found a match.

## Data

- **Khipus:** all 689 in the master cord table, read four ways: main cords in order; all cords with side cords after their parent; group totals; and each cord position from group to group.
- **Texts:** every figure in the 72 Spanish texts in order; the amounts of each kind of good within a text; and each column of four coded tables.
- Figures below 10 are skipped on both sides. This drops most prices, and also small counts.

## What counts as a run

The same numbers in the same order, forwards or backwards. One main-cord figure may be missed between matches, and up to two figures in the text, because prices sit between amounts. Each different number counts once. Rare numbers score more than common ones (minus the log of their frequency).

## Is the best run more than luck?

The best score over all khipus and texts is compared with the best score from 300 scrambled collections of each kind:

- **Look-alikes:** each number in a khipu is replaced throughout by a number of the same length and roundness drawn from the whole collection. Order and repeats stay.
- **Shuffled:** amounts are shuffled among the cords of the same khipu.

**Match:** the best score beats 95% of both kinds. Otherwise **no match**, and the top runs are listed only for information.

**Could it work?** Real runs of 4, 6, 8 and 12 figures are taken from the texts, 15% of figures are misread by one knot, and the search must score them above the 95% line.
