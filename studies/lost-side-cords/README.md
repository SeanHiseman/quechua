# The snapped side cords carried numbers

Exploratory research note · 31 December 2026 · Claude Code · [Rules fixed beforehand](RULES.md) · [Test](shortfall.py) · [Reproduce](#reproduce)

**Where a side cord has snapped off, the running account fails to close. The missing amounts are mostly small.** On Paracas and Santa many side cords survive only as stubs and are recorded as nothing. If they had been blank on purpose, the sums would close without them. On Paracas they never do exactly.

In rows of six, an amount from one row is split between a cord in the next row and that cord's side cords. For example, 2 + 3 = next 2 + its side cords. A lost side cord should leave the receiving side short.

## Result

Links that come within 3, or within 10%, of closing:

| | Short | Exact | Over |
|---|---:|---:|---:|
| Paracas, side cord lost | **15** | **0** | 0 |
| Paracas, side cords whole | 23 | 20 | 0 |
| Santa, side cord lost | 15 | 6 | 3 |
| Santa, side cords whole | 39 | 131 | 19 |

- **Test fixed beforehand:** short more often with a lost cord, p = 0.0011 on Paracas (2 khipus) and p = 0.033 on Santa (5 khipus). Under the rules this reads **"lost numbers"**.
- **Rival cause, more side cords on those pendants:** among cords with equal numbers of side cords, p = 0.14 on Paracas and 0.010 on Santa. Counting all links and not only near ones, 0.0015 and 0.012. The direction agrees everywhere, but Paracas alone is not secure on this point.
- **Not chance pairs:** with random sending rows, 3.8 near links would be expected at lost cords on Paracas (15 seen) and 13.9 on Santa (24 seen).

**How much of this is new.** Bonilla had already shown that links with broken cords close exactly less often, and most of the result is that. The new prediction was the direction, and it does not separate the groups. On Paracas, near misses with whole side cords also all fall short (23 of 23), as Bonilla found. So lost cords explain part of the Paracas shortfall, not all of it.

## An older reading fills three gaps

Radicati transcribed UR089 decades before the modern record. These readings come from Bonilla's transcription of his notes.

| Broken side cord | Needed to close | Modern record | Radicati |
|---|---:|---|---:|
| p119s1, dark brown | 2 | 0, "knot is broken, value cannot be determined" | **2** |
| p156s2 | 1 | 0 | **1** |
| p46s1 | 5 | 6, "broken right below knot" | **5** |

The other three near misses at broken cords on UR089 are not solved. On p26 and p148 he found no knots left either. On p44 he agrees with the modern 1, and the account needs 3. The first two matches were already noted by Bonilla and in [santa-cohorts](../santa-cohorts/README.md).

## What the dark brown cords on Paracas would have said

Twelve near links on Paracas have a lost dark brown side cord. None closes exactly, against 20 of 43 with whole side cords (p = 0.0012, not planned). Amounts needed:

| UR118 | UR119 |
|---|---|
| p26: 2, p29: 1, p114: 13, p126: 18 | p61: 4, p75: 4, p89: 2, p92: 1, p99: 1, p122: 2, p162: 1, p171: 4 |

These are conjectures. Each rests on one equation, p114 has a second broken side cord, and larger gaps were outside the window. Ten of the twelve are 1 to 4.

## What it means

- The dark brown side cords on Paracas were entries in the account, not marks for "nothing to record". What kind of entry stays unknown.
- Broken cords should be treated as unknown in any sum, not as 0.

## Limits

- The rules and the test did not change after the results. The dark brown count, the direction-only comparison, the random rows and the check against Radicati were added afterwards.
- The two Paracas khipus are related, and so are the five from Santa.
- Links follow the catalogue order and recorded values. Proposed corrections, such as 120 for UR118 p75, are not used.
- "Lost" covers every side cord with a broken end, including some that kept their knots.

## Best next step

**Ask the Museum of World Culture in Gothenburg for Henry Wassén's worksheet.** Looked up in its [online collection](https://samlingar.varldskulturmuseet.se/) on 31 December 2026:

- The [object record](https://samlingar.varldskulturmuseet.se/object/96582) is 1931.37.0002a-c. Part a is UR119, b is UR118 and c is UR125. The old [catalogue card](https://samlingar.varldskulturmuseet.se/object/1395620) calls them a "quipu in three parts".
- The card, signed by Wassén on 15 August 1973, points to a sketch of the values of the cords: "Sydamerika, Bibl.nr 22115", with a calculation scheme. The card for its companion UR113 cites a manuscript under B. 22015, so one of the two numbers may be a slip.
- The worksheet itself is not online. It may cover only part of the khipu. The display label on UR118 is hard to read in the photograph, but seems to say that the whole was not worked out, only the part at the upper right. That part has eight tagged cords, which fit p160 to p167.
- The photograph is too small to show the stubs.

Radicati's notes filled three gaps on UR089. If Wassén recorded the side cords, his figures can be set against the list above. The clearest cases are UR119 p89, p92, p99, p122 and p162, which should have carried 2, 1, 1, 2 and 1. A larger photograph, or loose dark brown fragments kept with the object, would serve too.

## Reproduce

From the repository root, with the [input data](../../data/README.md) in place:

```sh
python studies/lost-side-cords/shortfall.py count power test after
```

It takes a few seconds and uses the loader and exact test of [account-roles](../account-roles/README.md). `FROZEN.sha256` was saved before the test. The script matches it once the block between `# >>> Added` and `# <<<` and its stage name are taken out.

Sources: [side-cord-numbers](../side-cord-numbers/README.md); David Bonilla's package of 24 November 2026, notes on P390 to P393, `RADICATI_UR089.md` and `radicati_ur089_transcripcion.md` ([v1.0 record](https://doi.org/10.5281/zenodo.24387185)); the [Paracas](../paracas-fields/README.md) and [Santa](../santa-cohorts/README.md) studies.
