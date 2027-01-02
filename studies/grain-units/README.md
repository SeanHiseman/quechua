# Do any khipus match the recitations once fanegas are doubled?

Exploratory research note · 1 January 2027 · Claude Code · [Rules fixed beforehand](RULES.md) · [Script](grain.py) · [Reproduce](#reproduce)

**No match found.** In Quechua one *fanega* of grain is "two *poccha*", so a khipu could show 200 where the Spanish scribe wrote 100. I doubled every fanega figure in the 18 recitations that have them and searched 689 khipus again. The best run is no better than luck gives. The search would probably have found a run of eight or more figures, but not a short one.

This does not show that keepers counted in fanegas. The khipus that were read out may not survive.

## Result

Only runs with at least two doubled figures count.

| Compared with | Best real score | Score needed (95% line) | p |
|---|---:|---:|---:|
| Khipus with look-alike numbers | 9.4 | 9.9 | 0.11 |
| Khipus with shuffled amounts | 9.4 | 10.5 | 0.24 |
| Fake conversions (other goods doubled instead) | 9.4 | 11.6 | 0.42 |

The rules required beating all three lines. It beats none.

There are 52 runs of four or more figures. Shuffled khipus give 44 on average (p = 0.09) and fake conversions 56 (p = 0.61). Doubling grain does no better than doubling sandals or pots.

## Could it have worked?

I took converted stretches from the texts, misread 15% of the figures by one knot, and searched for them.

| Length of planted run | Found |
|---:|---:|
| 4 figures | 24% |
| 6 | 63% |
| 8 | 77% |
| 12 | 83% |

Most of these stretches come from two long Mantaro texts, m_07 and m_11, whose large numbers are easy to recognise. Checked after the result, runs of 8 are found 85% of the time in those two and 62% in the other 16.

## The three best runs

None reached a line, and each fails the check by hand. The rules asked for at least three agreeing numbers among the ten neighbours.

| Khipu | Text | Shared numbers (doubled in bold) | Neighbours that agree | Problem |
|---|---|---|---:|---|
| KH0529 (UR291A, Armatambo) | m_59, Canta 1549 | 300, **40**, 10, 400, **100** | 0 | The run crosses from one list of gifts into another, and the 10 is "10 months", not goods |
| KH0079 (AS066, origin unknown) | m_69, Machaca 1552 | **300**, **150**, **50**, 30 | 1 | Round, common numbers. The text has another grain figure (94) in between |
| KH0567 (HP037, Huacho) | m_69, Machaca 1552 | 10, 500, **300**, **50** | 1 | Common numbers. A coastal khipu and a highland text from near Lake Titicaca |

None of the three khipus has a recorded date. Place rules out none for certain, but nothing supports a link.

## What the parser got wrong

I read every fanega sentence before the search.

- The simple count of 289 figures includes two "250 medias fanegas" in m_59, which are already half-fanegas. 287 are right.
- It misses seven figures whose unit is only implied ("20 fanegas de maíz y 10 de papas"). With them there are **294 figures, and 274 reach 10 after doubling**.
- 13 carry a half ("77 fanegas y media"), which the earlier search dropped.
- The earlier parser gave 6 figures the wrong good and missed the named good for 27. This affects only the lists of single goods. Both are corrected here, and the earlier study is unchanged.

## By language label

A side note, not a test. The best score is 9.4 for texts labelled Quechua and 8.0 for those labelled Aymara. Neither reaches a line.

## Limits

- Only exact doubling was tried. A keeper who counted in *almudes*, or tied fanegas and almudes on separate cords, would be missed.
- Almudes stay separate figures. "2696 fanegas y 6 almudes" is 5393 *poccha*, but was searched as 5392 and 6. This affects only a handful of figures.
- The other goods doubled in the fake conversions have smaller numbers (median 60, grain 200), which makes that line stricter. The result does not depend on it, because the scrambled khipus are not beaten either.
- Planted runs were given in the order of the text, without extra cords in between. Real ones would be harder to find.
- The limits of the [earlier search](../recitation-search/README.md#limits) apply here too.

## Best next step

**Look for the unit inside the texts, not on more khipus.** If a keeper read *poccha* from the cords and the scribe halved them, odd counts would leave halves: "77 fanegas y media". If the cords held whole fanegas, halves should be rare. 13 of the 294 figures have a half, and some Mantaro entries have odd almudes, which *poccha* alone cannot give. Comparing halves, whole numbers and almudes text by text would show which recitations could have come from *poccha* at all. It needs no surviving khipu. Scribes may have rounded, so few halves would prove little.

## Reproduce

From the repository root. Needs `data/maestro_cuerdas.csv`, the Textos Andinos sentences and the coded tables described in the [UR231 study](../ur231-recitations/README.md).

```sh
python studies/grain-units/grain.py SENTENCES_CSV SCHEMA_DIR check luck real after
```

It takes about two and a half minutes and uses ten processes. `check` also repeats the earlier search without conversion and gets the same 22,516 amounts, 3,168 text figures and best score of 12.4. `FROZEN.sha256` was saved before the search. The script matches it once the block between `# >>> Added` and `# <<<` is taken out.

The texts are in copyright and are not included.
