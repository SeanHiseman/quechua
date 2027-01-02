# What khipu keepers would have called the things they counted

Research table, first version · 29 December 2026 · Claude Code · [Table](terms.csv) · [Check](check.py)

This lists 62 goods, people and measures named in colonial khipu recitations, with their Quechua and Aymara words from dictionaries printed between 1560 and 1614. 45 have both languages. **The table gives words, not signs.** No cord, knot or colour is linked to any of them.

## A prediction we can test: fanegas may be doubled

The *fanega* was a Spanish grain measure. The two languages handle it differently.

| Language | A fanega is | Number expected on the cord for 100 fanegas |
|---|---|---:|
| Quechua | *yscay poccha*, "two *poccha*" | 200 |
| Aymara | *maa huancara*, "one *huancara*" | 100 |

Two recitations suggest that some keepers did count in *poccha*:

- **Canta** (m_59, sentences 6 and 12) lists "100 pochas de maíz", then "250 medias fanegas de maíz y 250 medias fanegas de papas". 250 half-fanegas is exactly 250 *poccha*.
- **Sacaca** (m_17, sentences 25–29) gives a price per "poccha, que se entiende media fanega".

So when a document's fanegas are compared with cords, **try twice the written number as well**. Setlak (2022, 2024) proposes that the *poccha* sign itself was doubled. A doubled number is simpler, because khipus already record numbers.

Four things count against a general rule:

- Sacaca is labelled Aymara, yet it uses *poccha*. The language label alone does not tell you which unit to expect.
- The same Canta text later uses whole fanegas ("100 fanegas de maíz", sentence 27).
- The 1614 dictionary also glosses *poccha* simply as "hanega medida".
- Recitations from the Mantaro Valley (m_08 to m_11) go down to single *almudes*, finer than a *poccha*.

The doubling should be fixed as a rule before any cords are searched. Allowing it afterwards doubles the chances of an accidental match.

## Other patterns worth using

- **Units built from numbers.** A silver mark is "four *huarco*" in Quechua and "four *sara*" in Aymara. Amounts in marks may appear multiplied by four.
- **Money.** González Holguín gives *ccollque ccollque*, "silver silver", but also undoubled forms for coins. Doubling was not consistent even in speech.
- **Words that cannot separate the languages.** Silver, fine cloth, freeze-dried potatoes and tents have the same name in both.
- **Traps.** *Titi* is lead in Quechua and tin in Aymara. Bertonio spells gold and potato alike.

## Reading the table

`recitations` is how many of the 72 texts mention the term. `search` is the pattern used to count it. The count includes other meanings of the same Spanish word.

| Code | Dictionary | Language |
|---|---|---|
| ST | Santo Tomás, *Lexicon*, 1560 ([scan](https://archive.org/details/lexiconovocabula00domi)) | Quechua |
| AR | Anonymous, printed by Antonio Ricardo, 1586 | Quechua |
| AR14 | *Arte, y vocabulario*, 1614, catalogued under Torres Rubio ([scan](https://archive.org/details/arteyvocabulario00torr_0)) | Quechua |
| GH | González Holguín, *Vocabulario*, 1608 ([scan](https://archive.org/details/vocabulariodelal01gonz)) | Quechua |
| B | Bertonio, *Vocabulario*, 1612, 1879 reprint ([part 1](https://archive.org/details/vocabulariodela01bertgoog), [part 2](https://archive.org/details/vocabulariodela00bertgoog)) | Aymara |
| B-mod | Bertonio in a [modern-spelling transcription](https://archive.org/details/transcripcion-del-vocabulario-de-la-lengua-aymara-1612) | Aymara |

**A star (\*) means the entry is quoted from Setlak and has not been checked.** Entries without a star were read in the machine-made text of the scans, not on the page images. That text is poor in places, so check the image before quoting a spelling.

## Gaps

- Five terms have no Quechua yet and 13 have no Aymara.
- The recitations are Spanish. We infer that the keeper used the dictionary word.
- Quechua and Aymara may be the wrong languages for some khipus, including those from Santa and Leymebamba.
- Names of people and places are left out. Setlak covers them in chapters 16 to 19.

## Reproduce

```sh
python studies/khipu-terms/check.py PATH_TO_SENTENCES
```

`PATH_TO_SENTENCES` is `sentences.csv`, the sentences of the 72 [Textos Andinos recitations](https://www.khipufieldguide.com/textosbook/index.html). It is not included because the printed edition is in copyright.

## Sources

- Magdalena Setlak, *Hacia una lexicografía de los quipus*, thesis, Universidad Complutense de Madrid, 2022, chapters 15, 19 and 20 ([record](https://hdl.handle.net/20.500.14352/3836))
- Magdalena Setlak, "Una aproximación metodológica a la lectura de los quipus incas a partir de los quipus coloniales", 2024 ([doi](https://dx.doi.org/10.5209/reaa.83769))
