# Rules for comparing UR231 with the recitations

Written 29 December 2026 by Claude Code, before any match was calculated.

**Question.** UR231 repeats a form of 14 slots in six sections ([check](../colour-neighbours/README.md)). Does any Spanish record of a khipu reading repeat a list like it?

**Seen beforehand.** All UR231 values. The layout and some amounts of m_07, m_11, m_13-m_19, m_60, m_63, m_65 and m_69, and every sentence matching a search for stated absences. Jauja and Sacaca goods lists keep their order in 86-100% of item pairs.

**Known limit.** Five UR231 slots hold amounts. Read from any starting slot in either direction, five slots have only 12 distinct arrangements, so order alone cannot give p below 1/12. Test 1 therefore uses order and proportions together.

## Test 1: order and proportions

- UR231: the median non-zero total of each of the five filled slots.
- Texts: every text with at least three lists of five or more items. Four come from the coded tables of the khipu-semantic-alignment project (Sacaca 1551, Huaraz 1532 and 1558, Chucuito 1567). Two Jauja texts (m_07, m_11) are read by `compare.py`.
- Score: choose five list items in the same order as the slots, from any starting slot and in either direction. Allow one overall change of scale. The score is the largest disagreement in proportion that remains.
- Comparison: made-up sets of five amounts with the same smallest and largest values. Holm correction for six texts.
- Could it work? Take five real items from each text, disturb them by about 25% each, and see how often the test finds them at p < 0.05.

## Test 2: empty slots

Count the read-out accounts that name an item and say none was given, separately from answers to a Spanish questioner. If readers skipped empty slots, slots that are always empty cannot be compared.

## Test 3: exact numbers

- Read UR231 along each group, down each cord position through the six sections, and by group totals, skipping zeros. Read every text's figures in order.
- Find the longest run of identical consecutive numbers, forwards or backwards. Only runs with at least two different numbers of 20 or more count.
- Comparison: the same search after shuffling UR231's values within each group or column.

## Reading the result

- **Match:** a run of at least four numbers with p < 0.01 in test 3, or a text passing test 1 where the method finds planted lists at least half the time.
- **No match:** neither, in tests that could have worked.
- **Cannot tell:** test 1 finds planted lists less than half the time.
