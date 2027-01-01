# Rules: do other khipus repeat a list, with the first cords fixed?

Written 31 December 2026 by Claude Code, before any khipu other than UR263 was scored.

## Where the idea comes from

On UR263 two passes of one list match in the first two cords of each group and differ in the third ([ur263-list](../ur263-list/README.md)). If first cords name an entry on other khipus too, lists that return should match better in the front half of each group than in the back half.

## Already seen, not counted

- UR263 itself. UR277 (a list of twelve, [inkawasi-twelve](../inkawasi-twelve/README.md)).
- The running accounts of Santa and Paracas, which repeat by their own rule.
- UR005, UR1116 and AS090_N2, which an earlier study (report 30 of *What the khipus add up to*) named as weak candidates. That study looked for repeated stretches cord by cord and found them at chance level.

## Data

Khipus with ten or more groups of three or more main cords: 131, of which 126 count. Main cords only. Copies and pieces of one khipu count once, through the member with the lowest p.

## Score

- Groups are compared cord by cord: an equal pair earns log2(1 / share of that number on the khipu), two different whole cords cost 2, a broken cord earns half or nothing.
- **Front** is the first half of each group and **back** the last half. In groups of odd size the middle cord counts in both, so the two are treated alike.
- A list returns if a run of groups matches, in the same order, a run at least four groups later. Each pair counts only as far as it beats the places next to it. Blocks of similar groups therefore earn nothing.
- p is the share of random group orders that score as high (4,000, fewer once it is clearly not rare).

## Reading

1. **Which khipus repeat a list:** whole groups, Benjamini-Hochberg 5% over one khipu per family.
2. **Do first cords name the entry?** Count khipus where only the front returns (front p < 0.05, back not) and where only the back returns. Yes if the first are more numerous, one-sided p < 0.05, **and** more than twice as many as luck gives. Otherwise "not supported".

Power, on made-up repeats: with whole groups kept, 117 of 126 khipus at p < 0.005. With only the front kept, front finds 123 of 126 at p < 0.05 and back 48. On UR263: front p = 0.036, back 0.45, whole 0.16.
