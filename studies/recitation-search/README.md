# Do any khipu amounts appear in a Spanish recitation?

Exploratory research note · 29 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Script](search.py)

**No match found.** I searched 689 khipus for runs of amounts shared with 72 Spanish accounts read from khipus. The best run is about as good as the best run in scrambled data. A long passage would probably have been found. A short one could still be missed.

## Result

The search uses 22,516 cord amounts and 3,168 text figures of 10 or more. An earlier search by *What the khipus add up to* used 63 figures.

| Compared with | Best real score | Score needed (95% line) | p |
|---|---:|---:|---:|
| Khipus with look-alike numbers | 12.4 | 12.5 | 0.056 |
| Khipus with shuffled amounts | 12.4 | 12.9 | 0.11 |

The rules required beating both lines. It beats neither.

There are more runs of four or more numbers than in the look-alike data (1,603 against 869, p = 0.003). Shuffled khipus have just as many (1,584, p = 0.35). So khipus and texts favour the same common numbers, but not in a shared order.

## Could it have worked?

I took real runs from the texts, misread 15% of the figures by one knot, and searched for them.

| Length of planted run | Found |
|---:|---:|
| 4 figures | 8% |
| 6 | 36% |
| 8 | 62% |
| 12 | 86% |

## The three best runs

None reached the line, and each fails on inspection.

| Khipu | Text | Shared numbers | Problem |
|---|---|---|---|
| KH0052 (AS041) | m_14, Sacaca tribute | 20, 60, 80, 40, 130, 100, 10 | Only 2 of the 11 other first-year amounts occur on the khipu. The last two numbers are an egg price, not goods |
| KH0083 (AS070) | m_54, Cangallo | 12, 36, 14, 10, 20, 13, 41 | Small common numbers; neighbours disagree |
| KH0500 (UR264, Incahuasi) | m_13, Chucuito herds | 31, 39, 180, 44, 15 | Neighbours disagree. The text concerns herds and losses of the 1540s, far from Incahuasi |

## Limits

- Counts below 10 are ignored, so lists of small numbers were not tested.
- The figures come from a modernised transcription. Amounts written as *cuentos* are split into separate numbers.
- Eight accounts are answers to questions and 32 are summaries. They may not follow cord order.
- Khipus kept in the same archive can copy one another, so the 689 are not fully independent.

## Reproduce

Needs `data/maestro_cuerdas.csv`, the Textos Andinos sentences and the coded tables described in the [UR231 study](../ur231-recitations/README.md). The search takes about three minutes.

```sh
python studies/recitation-search/search.py SENTENCES_CSV SCHEMA_DIR
```
