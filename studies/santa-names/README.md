# Do the Santa khipus name people by colour?

Exploratory research note · 28 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](names.py) · [Follow-up checks](checks.py)

**No support for it in this census.** Medrano and Urton (2018) suggest that each six-cord group on six Santa Valley khipus is one tribute payer in a 1670 census, and that the first cord's colour stands for a first name. The colours do not fit the names better than shuffled names do. They behave more like a way of keeping neighbouring groups apart.

## The simplest reason

| Rank | First name | People | Colour | Groups |
|---|---|---:|---|---:|
| 1 | Juan | 35 | AB | 20 |
| 2 | Francisco | 12 | W | 19 |
| 3 | Pedro | 11 | YB | 18 |
| 4 | Domingo | 9 | RB | 17 |
| 5 | Diego, Agustín, José, Alonso | 6 each | AB:LG, RL | 6 each |

One name dominates the census. On the cords four colours are almost equally common. If one colour meant Juan, at least 15 Juans would be missing from it. The paper compares 30 names with 32 colours and 14 single-use names with 17 single-use colours. Those totals are close, but they hide this difference.

## The test

The rules and code were fixed before the name list was opened. `FROZEN.sha256` holds their checksums.

| Test | Result | Needed for support |
|---|---|---|
| Names within halves, better of the two published splits | p = 0.14 | below 0.05 |
| Other khipus whose colour counts fit the names as well as Santa's | 4 of 23 | at most 1 |

By the fixed rules this counts **against** the proposal. No secondary test passes: Medrano and Urton's split p = 0.09, FitzPatrick's (2024) 0.96, any three-and-three split 0.55, without UR090 0.69. In invented censuses where colour really was the name, the main test found the link 90% of the time even with 30% of names garbled.

## What the colours may be doing instead

This check was made after seeing the result. Only **1 of 127** neighbouring pairs of groups shares a colour. Shuffling the groups within each khipu gives 12.5 on average, and only 1 of 20,000 shuffles gave as few as 1. In the census list, 16 neighbouring pairs share a first name. A colour that must differ from its neighbour is useful for finding your place. It leaves little room to spell out a list with 35 Juans, unless people were arranged to avoid repeats. Other khipus do not share this habit ([follow-up](../colour-neighbours/README.md)).

## A caution about the halves

The paper gives a 4.48% chance that the recto and verso counts (63 and 70) match a division of the lineages by accident. That holds for one split chosen in advance. Allowing any three-and-three split, 68 of the 134 possible counts match equally well. Three of the ten such splits fit the actual count. The match between attachment and halves may still be right, but this figure is not evidence for it.

## Changes and limits

- **Change from the rules.** The printed list uses abbreviations missing from the fixed list (*juo, Po, franco, Agn, Migl, Germo, Domo*). They were expanded in the data file, as were *juco, donmingo, Alons, xpual, Lorenso* and *Felis*. This gives 27 names, 10 used once, against the published 30 and 14. Expanding abbreviations only gives 31 and 15, p = 0.29 and 2 of 23. The conclusion is the same.
- One UR090 first cord is recto in the database and verso in the paper (64 recto here, 63 published).
- The result concerns this census, this colour rule and these six khipus together. Radiocarbon dates suggest the khipus may be older than 1670. If they record other people, the census cannot test their names.

## Reproduce

Copy table 4 of Medrano and Urton, "Toward the Decipherment of a Set of Mid-Colonial Khipus from the Santa Valley, Coastal Peru", *Ethnohistory* 65(1), 2018, [doi:10.1215/00141801-4260638](https://doi.org/10.1215/00141801-4260638), into `data/santa_names.csv` with columns `lineage, written, name`. `name` holds the expanded name without *don*. The table transcribes Zevallos Quiñones (1991). Then run from the repository root:

```sh
python studies/santa-names/names.py power
python studies/santa-names/names.py test data/santa_names.csv
python studies/santa-names/checks.py data/santa_names.csv
```
