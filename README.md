# A four-cord colour pattern in three Ica-region khipus

Exploratory research note · 26 December 2026 · Analysis and writing by OpenAI Codex · [Code](ica.py) · [Reproduce](#reproduce)

[Follow-up study of colour, quantity and branching on UR058 and UR093](markers.md)

[Reading a Santa Valley account across 100, with a scaled knot diagram](santa.md)

[Which quantities move together? Testing livestock and tribute readings on four Santa khipus](cohorts.md)

[Can cord colours distinguish two balances? A test on Santa and Paracas records](openings.md)

[Reading a Chucuito herd account and testing a possible 507-animal reassignment](chucuito.md)

[Two possible adjustment entries linking the tied khipus at Inkawasi](physical.md)

[Two possible hundreds and a test of dark-brown endings on UR113](nazca.md)

[A missing colour in Nazca and two possible hundreds on UR058B in Arica](registers.md)

[Twenty recurring positions, a movable field and two disputed knots at Leymebamba](leymebamba.md)

[Two accounts of 225 and a change in the order of four rows at Leymebamba](cycles.md)

[Eight matching breakdowns on UR005, tied pairs on UR007 and a short loop on UR006](readings.md)

A khipu records information on cords. Some carry numerical knots, and their placement and colour offer clues to how to group the numbers. **Could a reader recognise a type of entry even when the colours change?**

On three khipus already linked by their numbers, two mottled cords precede two different plain colours. One of the mottled cords combines exactly those two plain colours. The combination can move between the first two cords while the quantities keep the same order.

In the Open Khipu Repository (OKR 2.1.0), this rule selects 16 four-cord groups on just those three objects. Fourteen have four positive readings. **All 14 rank from largest to smallest as third, first, fourth, second.** Only 2 of 255 other four-cord groups with comparable colour records and four positive values follow that order.

These observations come from three related objects, with several repeated rows. The rule was developed after inspecting the family. It is a hypothesis about a local accounting convention. The evidence does not identify the goods or people counted, establish a connection to spoken Quechua, or supply a translation.

## See the pattern

Each cell gives the recorded colour and the number on one pendant. A colon means mottling. Bold marks the mixture of the two plain colours at the right. G numbers are one-based OKR groups.

| Object and example | First | Second | Third | Last |
|---|---:|---:|---:|---:|
| KH0159 (AS143), G3 | **B:YG** · 9,094 | BB:YG · 4,156 | B · 22,469 | YG · 5,343 |
| KH0165 (AS149), G4 | **B:GG** · 1,430 | LB:B:GG · 670 | B · 3,410 | GG · 820 |
| KH0196 (AS179), G1 | B:BB · 1,430 | **B:G** · 670 | B · 3,424 | G · 820 |

Look at the bottom two rows. The exact mixture moves from the 1,430 cord to the 670 cord. The two numbers stay put. That weakens a reading in which “the mixture of the last two colours” always names one particular field. It fits a convention in which the **whole group** is recognisable and the **position** helps identify each field. The exact colours could still matter locally. The mixture has no implied arithmetic operation.

### What was known and what this test adds

Marcia and Robert Ascher described repeated colour sequences, varying widths and subtotals. [Muravev's research log](https://github.com/VladimirMoor/khipu-links/blob/main/docs/project_log_ru.md) and [summary](https://github.com/VladimirMoor/khipu-links) already link the three objects numerically and give the near-repeat above. David Bonilla's *Group 4 of VA 47096 (AS143) equals groups 1 and 2 of VA 44866 A (AS149)*, v1.1, sections 1–4, reviews that history. His [P692 analysis](https://zenodo.org/records/25274105/files/ANEXO_PRERREGISTRO_P689_P691_P692.md) found little literal colour agreement across the linked totals. [Storozhuk's E06](https://github.com/storozhukkk/khipu-research/blob/e39ce686e4072ee7d465c2030363d05ed80bfcfa/experiments/E06.md) shows that sorting those totals by size recovers the same match.

The contribution here is a **test of relationships between colours**, including a search for competing positions, a comparison with the numerical order and conditional readings for damaged cords. Priority for this particular test has not been established. The numerical links, individual sequences and fourth-position omission are prior work.

Two historical methods suggested the test. [Alice Kober's work on Linear B](https://sites.utexas.edu/scripts/wp-content/uploads/sites/3428/2020/06/2003-TGP-ArchaeologyAndText.pdf#page=13) used recurring forms with changing endings to identify structure before assigning sounds. [Comparisons of Egyptian royal names](https://assets.cambridge.org/97811070/53649/excerpt/9781107053649_excerpt.pdf#page=10) checked proposed sign correspondences against another known name. Here a shorter sequence tests what can disappear, and independently legible quantities constrain the alignment. Neither analogy requires a phonetic script.

## Which position can disappear?

Align the shorter sequences with their longer counterparts. A dash means no pendant at that position. It is distinct from an existing blank cord or a broken one.

| Object | Groups | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| KH0159 | 1, 4 | B:YG | BB:YG | B | BB | YG |
| KH0159 | 2, 3, 5 | B:YG | BB:YG | B | — | YG |
| KH0165 | 3, 10 | B:GG | LB:B:GG | B | B | GG |
| KH0165 | 4–9, 11–16 | B:GG | LB:B:GG | B | — | GG |

On KH0159 the colour of the extra cord is unambiguous. On KH0165 either B could disappear. The subtotals settle the question if each field adds nonnegative quantities. In groups 4–9, **even the smallest** third cord is 940, larger than the entire fourth-field total of 660. In groups 11–16 the minimum is 1,480 against a total of 690. No surviving third cord can go into the fourth field. This argument tolerates several discrepancies elsewhere in the sums.

I searched all 60 ways to choose the extra position in a five-cord row, a mixed position in the remaining four, and two other positions as its plain components (5 × 4 × 3). The four surviving colours must match a real short row on the same object, in order. Different objects can use different palettes. No knot values enter this search.

| Search | Four / five-cord groups | Objects with both widths | With any exact deletion | Objects sharing a rule |
|---|---:|---:|---:|---|
| OKR, plain and mottled | 526 / 472 | 73 | 34 | KH0159, KH0165 |
| Exclude the three linked total rows and all groups with broken or cut cords | 307 / 268 | 36 | 20 | Same pair |
| Also allow barber-pole and % combinations in the original sample | 590 / 579 | 84 | 42 | Same pair |
| 689-object master table, plain and mottled | 674 / 558 | 82 | 41 | Same pair |

Only the fourth-position deletion with the first cord combining the third and last was shared. Ignoring order admits KH0500 as well. Allowing different palettes even within an object under the broader colour definition adds another pair, KH0123 and KH0500. Applying the exact test to widths 3–4 and 5–6 also finds other pairs. The specificity is local to the question tested.

## How strong is the link to numbers?

KH0196 has no corresponding five-cord group. After inspecting its first group, I allowed either leading cord to carry the mixture in the four-cord test. The rank follows from dropping field four in the previously known five-field totals (KH0165 G1 and G2, KH0159 G4). Each ranks 3, 1, 5, 2, 4. The old fifth field becomes the fourth cord of the short form.

* Of 526 colour-readable groups of four, 269 have four positive readings. The colour rule selects KH0159 G2, G3, G5, KH0165 G4–9 and G11–16, and KH0196 G1. KH0165 G9 and G16 have unknotted pendants and fail the strict ranking if those blanks count as zero. The positive-only result covers 14 rows, 11 distinct number sequences and **three related objects**. Of those 14, twelve have no broken or cut cords, all on the first two objects. The second cord of KH0196 G1 is recorded as broken.
* Among 269 eligible positive groups, the other two rank matches are KH0165 G21 and KH0443 G8. In the overlapping master table the comparison is 14/14 versus 4/337. The broader OKR colour test gives 14/14 versus 2/289.
* The colour condition identifies a family in this sample. It adds little once the object is known. In particular, KH0165 G21 has the same rank without the colour pattern. Shared workshop practice, a common accounting form, or a shared cataloguing convention remain possible. The samples overlap and rows repeat. No independent significance test or historical direction of copying is claimed.
* The search began with colour swaps and single omissions. The known arithmetic led me to this family before I specified the rule. A possible test on new data is to mark groups from colour alone in a newly transcribed Ica account, record which have missing or damaged knots, then uncover the values. A different ordering on intact groups would weaken the proposed reading. The sharpest prediction is that the third cord carries the largest quantity even when the second cord carries the mixture.

## What can be recovered on KH0165?

**Pendant 14 probably carried 660 under the subtotal reading.** It is a five-centimetre broken remnant with no recorded knots. The fourth field in G17–25 gives 220 + 110 + 110 + 110 + (absent) + 10 + 100 + 0 + 0 = 660. The last two are full-length pendants without numerical knots. The higher total p4 is 660, and the other object gives 1,350 − 690 = 660. These constraints depend on the same accounting relationships.

**Pendants 70, 75 and 104 may each have carried 90.** The second field of G17–25 survives as **30**, **10**, 90, 70, 80, 80, 90, **60**, 40. The three bold entries are broken. Their recorded lengths (13, 13.5, 13 cm) coincide with the recorded positions of their last knot clusters. The other six total 450. The subtotal p12 reads 720, also obtained from the higher total 4,049 − (4 × 670 + 550 + 99). That leaves 270 for the three cords.

If all three were two-digit multiples of ten like their intact neighbours, only 90 + 90 + 90 works. This would make G18 and G19 identical across all five fields. If units could be lost, **406 ordered triples** from the surviving values up to 99 work. If the subtotal were ten lower, three tens-only solutions work. A break at the recorded knot position permits investigation of loss within a cluster but does not establish it. Inspecting the original ends and recording sheets would test that physical assumption.

I left the source readings unchanged. G17–25 still give 2,980 against 3,080 in field three. G10–16 exceed G2 by 2 in field one and fall short by 270 in field three in this OKR snapshot. The [Field Guide's indexed sums](https://www.khipufieldguide.com/notebook/fieldmarks/indexed_pendant_sum/html/KH0165.html) use 3,303 at p47 where local OKR gives 3,033, accounting for that last difference.

## Reproduce

Use Python 3.11 or later. Save [ica.py](ica.py), [khipu.db](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db) and [maestro_cuerdas.csv](https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv) together in one directory. From there run `python ica.py`. The script reads local files, prints the matching groups and discrepancies, and checks the main results with assertions. It uses only the Python standard library.

For a shell with curl, the following commands download the two inputs from pinned revisions. Run them in a fresh directory containing the script.

```sh
curl -fL -o khipu.db https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db
curl -fL -o maestro_cuerdas.csv https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv
python ica.py
```

The SHA-256 checksums for these downloads are `607913034a0f478c5c792025d0c3cab8a9a8f05223ed6bc9c2990122a8c1c4db` for the database and `9f7b61bc85f76c47186692d514d59fbc465967df18eebd918371d91a732fdac1` for the CSV with LF line endings. The CSV in the source archive uses CRLF and yields the same results.

### Sources and inclusion rules

* [Open Khipu Repository Team, OKR 2.1.0](https://github.com/khipulab/open-khipu-repository/tree/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970) supplies level-one pendants, ordered within recorded clusters. Require consecutive pendant ordinals and within-cluster numbering from one. Use one colour record per pendant, remove spaces and ignore the ordering of components within a mixture. Exclude the entire group if any colour is unavailable or outside the tested notation. Sum each pendant's own recorded knot values. Group and pendant numbers in this note start at one.
* [What the khipus add up to, v2.1.2](https://github.com/dariodemh/quipus/tree/867b59078ca5014e2f3255983ee1936c08bab9b6) supplies `maestro_cuerdas.csv`, using `tipo=p`, `nivel=0`, recorded row order and the supplied group labels. This is a transcription check on overlapping data. The [Ascher notes extracted there](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/n_databook/notas_ascher.csv) give the group structure in AS143 notes 2–3 and AS149 notes 3–6. Use KH identifiers to avoid the VA44866 A/C catalogue discrepancy discussed by Bonilla.
