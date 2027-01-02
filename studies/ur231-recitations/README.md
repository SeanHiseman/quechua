# Does a Spanish recitation match the form on UR231?

Exploratory research note · 29 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Script](compare.py)

**No match found, and most of the comparison could not have found one.** UR231 (KH0468, Ica/Pisco) repeats a form of 14 slots, some of them always empty ([earlier check](../colour-neighbours/README.md)). The Spanish accounts read from khipus leave empty items out, so the feature that makes UR231 distinctive is missing from them.

## The form

Each section is a table of slots by cord positions, with up to 12 positions in the same order throughout.

| Slot | Median total | Positions with amounts |
|---:|---:|---|
| -3 | 34 | only the first |
| -2 | 74 | only 7 to 11 |
| 0 | 193 | 1 to 10 |
| 1 | 3,249 | 1 to 12 |
| 3 | 442 | 1 to 10 |

In sections 2 to 6, slot 3 always has 10 to 12 on the sixth cord. Where the seventh is legible it has 15 or 16.

## Results

| Test | Result | Reading |
|---|---|---|
| 1. Order and proportions, 7 texts | Best is Jauja m_07: p = 0.07, or 0.50 after correcting for seven texts | Cannot tell for six texts; no match for Chucuito 1567 |
| 2. Empty items stated in 29 read-out accounts | None | Empty slots cannot be compared |
| 3. Runs of identical numbers, 4,702 figures in 72 texts | Longest run 3; shuffled UR231 does as well 65% of the time | No match |

**Test 1.** I planted five real items from each list, disturbed by about 25%, and looked for them. The test found them 7% to 37% of the time in six texts and 93% in Chucuito, where UR231 clearly does not fit (p = 0.78). Five amounts are too few to pick out one list among many goods.

**Test 2.** I read every sentence with a negative word in the 29 accounts classed as read-out numerical records. None names an item and says that none was given. The opening of m_27 is unclear. Statements such as "no clothing in the first four years" do occur, but in answers to Spanish questioners: 15 sentences in m_19 (Chayanta) and about ten in m_17 (Sacaca). There the questions may have set the list.

**Test 3.** As a check, the same search finds the five-number run that UR108 shares with UR231, a link already proposed in *What the khipus add up to*. A recitation that read out a row or column of UR231 with few errors should therefore have been found.

## What this means

- The categories on UR231 remain unidentified. This is not evidence that they were goods, people or anything else.
- Jauja and Sacaca lists do keep a steady order: 86% to 100% of item pairs. Repeated lists with items left out are what a form like UR231 would produce when read aloud. That is consistent, not a match.
- A useful comparison needs a source that lists empty items too, or a second khipu with the same form.

## Changes and limits

- The rules named six texts. A seventh, m_59 (Canta), met the fixed condition and was included.
- The Jauja lists were read automatically by matching goods words. Amounts given in *cuentos* were skipped. Some errors are likely.
- Section 1 is one group short, so its second group was used for slot -2.
- 150 of UR231's 864 pendants are broken, which can shorten true runs.

## Reproduce

Needs `data/khipu.db`, a CSV of the Textos Andinos sentences (`text_id`, `text_language`, `text`) and the coded tables in `data/colonial_schemas` of the khipu-semantic-alignment project. The texts are in copyright and are not included.

```sh
python studies/ur231-recitations/compare.py SENTENCES_CSV SCHEMA_DIR
```
