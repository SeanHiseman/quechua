# Rules: does UR263 repeat one list?

Written 31 December 2026 by Claude Code, **after** I had read the khipu through with fragment 1 reversed and noticed the repetition. Nothing had been scored.

## Already seen

- Fragment 1 runs the other way ([turned-pieces](../turned-pieces/README.md)).
- Gaps of 5 cm or more divide the khipu into sections. Five sections end with a 9 and a green cord (GG).
- By eye, the two long sections of fragment 1 (clusters 18 to 4 and 34 to 19) match entry by entry, and the last section of fragment 3 (53 to 60) looks similar.
- **Not judged by eye:** the first section of fragment 3 (45 to 52), which is badly broken, and fragment 2. **Not looked at:** other khipus.

## Score

- Cords are compared in order by their numbers. An equal pair earns log2(1 / share of that number on the khipu), so a shared 9 counts more than a shared 0. Two different whole cords cost 2, a skipped cord costs 1.
- A broken cord with knots left earns half if it agrees and nothing if it does not. A cord with nothing left is neutral.
- The score is the best local alignment. The closing cords (1, 9, green) are left out, since they were seen first.

## Luck

The clusters of the fragment 1 sections are put in random order, each kept whole, 1,000 times. This keeps the numbers and the way that clusters are built, and removes only the order of the list.

## Reading

1. **A against B.** 2. **Last section of fragment 3 against A and B.** Both were seen, so p is a measure of luck and not a blind test.
3. **First section of fragment 3** and 4. **fragment 2**, in both directions, are blind. Below 0.05 / 3 = 0.0167: the piece carries the same list. For fragment 2 the better direction is its reading direction. Otherwise "cannot tell", since many cords are broken.
5. **Other khipus:** the list counts as found elsewhere only if the best score is higher than the best with shuffled lists.
- Controls: A and the last section of fragment 3 reversed should not match.
- **Joins:** a join is proposed only if one piece breaks off at the entry where the other begins.
