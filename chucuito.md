# A possible misplaced group of 507 animals in a Chucuito khipu recitation

Exploratory research note · 27 December 2026 · Analysis and writing by OpenAI Codex · [Code](chucuito.py) · [Reproduce](#reproduce)

**Three successive deductions appear to belong to an earlier account.** Moving them together would balance two accounts exactly, without changing a number. Their wording and the order in which events recur elsewhere in the document favour the same reading.

This is a proposal about a Spanish record of khipu testimony. We have the text and the named transactions. We have no identified set of cords for this document. The opening numbers differ from those in the [search for a documentary counterpart to Santa Valley UR089](archive-search.md).

## Two accounts that disagree by exactly the same amount

Use the Spanish sentence numbers in [Khipu Field Guide, recitation m_13](https://www.khipufieldguide.com/textosbook/recitations/m_13.html), from Pärssinen and Kiviharju's *Textos Andinos*, vol. I, ch. 8. There are seven towns and four animal classes per town. Each account starts with an amount in custody and a second amount delivered. The remaining numbers describe what happened to those animals. I tested whether the deductions exhaust the two amounts.

| Account | In custody + delivered | Deductions in current order | Difference |
|---|---:|---:|---:|
| Chucuito, *carneros pacos*, sentences 20–25 | 1,052 + 131 = 1,183 | 494 + 56 + 120 + 6 = 676 | **+507** |
| Acora, *ovejas grandes*, sentences 34–44 | 613 + 142 = 755 | 318 + 27 + 61 + 18 + 206 + 125 + **11 + 446 + 50** = 1,262 | **−507** |

Acora balances at sentence 41. The next three entries describe **11** taken in a raid by Carvajal's people, **446** handed over in Chucuito to Centeno and Villegas, and **50** given to Centeno at the Desaguadero. Sentence 45 opens another Chucuito account.

**I propose reading sentences 42–44 as the continuation of 20–25.** Chucuito then accounts for all 1,183 animals and Acora for all 755. Both towns' other accounts stay in place. A place of delivery alone cannot establish the owner.

### Could a different move work?

I checked every pair of equal and opposite nonzero discrepancies and every subset of deductions in the account with excess deductions. Exactly two subsets resolve two accounts. The other solution moves 61 and 446 from sentences 38 and 43. Only the three-entry solution is contiguous.

There is a second way to distinguish them. Elsewhere the events often follow this order, with intermediate entries sometimes absent.

| Code | Meaning used for this test |
|---|---|
| C | Movement to Cuzco |
| M | Death |
| P | Villanueva |
| A | Carvajal, apart from explicit raids |
| R | Raid or theft |
| V | Centeno, often with Villegas, apart from the separate Desaguadero entry |
| D | Desaguadero delivery |

Nineteen consecutive accounts starting at sentences 46 through 201 follow **C M [P] [A] [R] [V] D**. Brackets indicate optional events, in that order. The code describes the Spanish clauses. It makes no assumption about the shape or colour of a sign.

| Treatment | Chucuito, starts at 20 | Acora, starts at 34 |
|---|---|---|
| Current grouping | CMAP | CMARVDRVD |
| Move the two scattered entries | CMAPAV | CMRVDRD |
| Move the three consecutive entries | CMAPRVD | CMARVD |

The consecutive move leaves Acora with the exact sequence seen in **eight other accounts**. Both accounts then end in the same three events. Chucuito still has Carvajal before Villanueva, an exception to the common order. The proposal extends the regular stretch to 20 accounts. All four final Cepita accounts depart from that full pattern.

Across all 28 accounts the number balancing rises from **19 to 21**. The sum of absolute discrepancies drops from **1,158 to 144**. The signed overall discrepancy stays at −122. Seven accounts still disagree, the largest by 91. I have left those readings alone.

## How much meaning can we recover with the words hidden?

I used the **unchanged** transcription for the main test. For each town, set its four accounts aside and learn the most common first, second and last deduction from the other six towns. Every round predicts Cuzco first, deaths second and Desaguadero last. Compare with the words in the withheld town.

| Test | First correct | Second correct | Last correct | All three correct |
|---|---:|---:|---:|---:|
| Recited order | 25/28 | 25/28 | 21/28 | 20/28 |
| Sort deductions largest first, relearn and retest | 16/28 | 11/28 | 7/28 | 0/28 |

That gives **71 of 84** individual labels from position, versus **34 of 84** from rank by size. The first two readings can fail separately. For example, the account at 219 begins with Cuzco, but puts deaths last.

For a harder test, hide **all** event labels. Use only other towns' accounts with the same number of deductions. Divide each quantity by the two opening amounts added together. Choose the example with the smallest sum of absolute differences at corresponding positions and copy its sequence of labels. Break ties by document order. The nine-deduction account at 34 has no same-length example, so all nine entries remain unclassified.

| Rule | Correct event labels | Entire lists correct |
|---|---:|---:|
| Most frequent list of that length | 88/155 | 8/27 |
| Closest proportional deductions | 100/155 | 10/27 |
| Closest proportional opening amounts and deductions | **108/155** | **13/27** |

**An example that works.** At Yunguyo, sentences 192–199, the closest example comes from Pomata at 98. The inferred reading is that 595 animals in custody plus 51 received were accounted for by 179 sent to Cuzco, 57 dead, 62 taken by Carvajal, 120 stolen, 103 given to Centeno and Villegas, and 125 delivered at the Desaguadero. All six categories agree with the text and the amounts sum to 646. The names come from the comparison record.

**An example that fails.** At Ylave, sentence 125, the prediction puts Villanueva and Carvajal in the middle. The text gives Carvajal and a raid. Both versions have the same number of entries and the same first two and final two categories.

With the proposed reassignment the closest full comparison gives 119/164 labels and 14/28 complete lists. I chose the tests after reading this document. The towns share a recording tradition and possibly an editor. The comparison cannot distinguish conventions of knotting, oral presentation, interrogation, transcription or later editing.

## Implications for the Santa and Ica readings

**Deductions have several meanings.** Deaths account for 1,479 of the 27,816 animals in the listed deductions, about 5.3%. This is a share of reported removals during particular events. It is not an annual mortality rate. An attached cord that reconciles an account could represent a delivery or loss. The [Santa turnover bounds](openings.md) require no assumption about why units left.

Within each town and each of the two size or type labels, divide deaths by the sum of the two charges. The *carneros* share exceeds the *ovejas* share in 12/14 comparisons and in 5/6 where both accounts already balance. This is a reason to test differential losses if independent evidence for paired animal classes emerges. It does not establish such classes on UR089.

**Rank can be regular even for named categories.** In all seven towns the initial amount rises in the order *carneros grandes*, *ovejas grandes*, *carneros pacos*, *ovejas pacos*. This holds after grouping accounts by town, even where they are separated in the text. It gives a concrete example of stable rank like the [four-field Ica pattern](README.md). Similar ranking alone cannot transfer the names to Ica.

**Physical check.** I searched 42,558 unambiguous main-pendant positions across 686 catalogue identifiers for consecutive values within any one of the 28 accounts, using both groupings. No four-number run matched in catalogue order. Three triples matched, (18, 2, 3) twice and (17, 12, 21) once. The search excludes ambiguous ordinals, gaps, reversal, subsidiaries and alternative decimal readings. It supplies no physical identification.

## What would decide the proposed move?

[Pärssinen, *Tawantinsuyu*, p. 43, note 46](https://www.doria.fi/bitstream/10024/170176/1/SH043_opt.pdf#page=44) gives the lead **Archivo General de Indias, Audiencia de Charcas 37**, an unfoliated eight-leaf account. Check the page breaks, headings, column layout, marginal additions and continuation marks near 25–27 and 41–46 against the printed edition. A heading assigning the three entries explicitly to Acora would weigh against this reading. The online text alone cannot locate the source of the discrepancy. The site's 1546 date also deserves checking because the account mentions the battle of Huarina, dated to 1547 in Pärssinen's note 47.

## Reproduce

Save [m_13.html](https://www.khipufieldguide.com/textosbook/recitations/m_13.html) as page source beside [chucuito.py](chucuito.py) and the [pinned master CSV](https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv). Run `python chucuito.py` with Python 3.11 or later. The program reads the inputs locally. The HTML used here has SHA-256 `f2035375fcd0a4104c641cddaa466853a2bd134fb21727a7b3368b0d56fd5a06` with LF line endings.

The 245 Spanish sentences agree with the local recitations CSV. The script uses the repeated royal custody phrase to locate the 28 opening quantities. It splits the two transactions in sentence 52 and reads the spelled-out number in 189 as 27. The English sentence numbers differ. The physical check takes `tipo=p`, `nivel=0` and consecutive unique p-numbers. No manuscript image or source transcription is redistributed.

The four animal classes and the archival source are prior scholarship. The proposed reading and prediction tests are exploratory. I have not established priority or checked the original manuscript.
