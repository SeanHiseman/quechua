# Rules for the Santa name test

Written 28 December 2026, before the census names were read. Analysis by Claude Code.

**Question.** Medrano and Urton (2018) suggest that the colour of the first cord in each six-cord group stands for a tribute payer's first name. Does the 1670 name list support that?

## Already known when these rules were written

From the paper, with pages 10-11 (the name list, table 4) left unread:

- 133 groups, 32 first-cord colours, 17 used once. 130 named people, 30 first names, 14 used once.
- The size of each lineage, the two published ways of splitting the six lineages into halves, and that two people are called Diego.
- The paper reports a "significant correlation" between colour and first name. The pages read give no test of it.

## Fixed choices

- **Cords.** The 133 published groups, rebuilt from Open Khipu Repository 2.1.0. Use the first cord's colour, ignoring colour order within a mixture. This gives 33 colours, 17 used once.
- **Halves.** Attachment as recorded. The one unread attachment (UR092) counts as recto, as published.
- **Names.** First word only, without accents or case. Merge only the spelling variants listed as `SAME` in `names.py`. Any further merge is reported as a change.

## Tests

1. **Names within halves (main test).** Give each colour its best single name, one to one, keeping recto and verso counts apart. Count what is left unexplained. Compare with the same score after shuffling names among the 130 people, which keeps lineage sizes and name totals. Take the better of the two published splits, in the real and shuffled lists alike.
2. **Is Santa special?** Compare the name counts, sorted by size, with the Santa colour counts and with the first 133 colour changes on each of the 23 other khipus that have that many.

Secondary: each split alone, any three-and-three split, and Santa without the mixed khipu UR090.

## How to read the result

- **Support:** test 1 has p below 0.05 and at most one of the 23 other khipus is as close as Santa in test 2.
- **Against:** test 1 has p of 0.05 or more. In invented censuses where colour really was the name, test 1 found the link in 100% with a tenth of names garbled, 90% with three tenths and 41% with half. The invented censuses assume the split into halves is right.
- **Mixed:** test 1 passes and test 2 fails, or only a secondary test passes.

A pass would support a link between colours and names in this one set. It would not show which colour is which name wherever counts are tied, or that colour spells sounds.
