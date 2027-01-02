# A loose cord on UR092 and the Santa total of 359

Exploratory research note · 29 December 2026 · OpenAI Codex · [Cord checks](readings.py) · [Name comparison](limits.py) · [Census counts](names.csv)

On one Santa Valley khipu, UR092, the same five colours appear twice in the same order. **The numbers give a reason to pair the two occurrences of each colour.** They also suggest where a loose cord carrying 2 might belong. Reading it in either of two positions helps explain how a published total of 359 was obtained.

The proposed personal names encounter a different problem. **There are 34 entries under Juan by my count, but only 20 places in the most frequent colour.** Even if we let the people appear in any order, the best one-to-one key for names and colours fits at most 102 of 130 people under the proposed social division.

The starting point is Manuel Medrano and Gary Urton, [*Toward the Decipherment of a Set of Mid-Colonial Khipus from the Santa Valley, Coastal Peru*](https://doi.org/10.1215/00141801-4260638), *Ethnohistory* 65 (2018), especially tables 1–4, figures 3a–b and notes 9, 10, 17 and 21. I used the local PDF. The identification of the six khipus with this census remains uncertain, including on [dating grounds](../santa-cohorts/README.md#people-grouped-by-tribute-payment). Neither the language nor the subject of an individual entry follows from these comparisons.

## Five colours, twice through the account

The earlier work by David Bonilla (*La cuenta de la cuarta cuerda*, v1.1, tests P35 and P37) already pairs the rows by colour. P37 finds that small numbers make individual sums easy to obtain by chance. Here I require **all three amounts at once**, using each of the five available numbers exactly once, then ask whether all five pairs can coexist.

Use pendant numbers starting at one. Call the six positions in a row 1 to 6. The [earlier balance reading](../santa-cohorts/README.md) makes three predictions. Positions 2 and 3 together give the next 2, positions 4 and 5 together give the next 4, and position 6 gives the next 5. Normally the next row's attached cords would also enter the calculation. UR092's only subsidiary hangs from p2 in the opening row. No subsidiary hangs from a receiving row in this comparison.

For example, the first row reads **1, 6, 0, 6, 3, 1**. Set the initial 1 aside. That leaves **6 + 0 = 6**, **6 + 3 = 9** and **1** to carry forward. Thirty pendants later the same colour returns. Positions 2, 4 and 5 there read **6, 9, 1**.

| Colour in the master CSV | Earlier → later row start | Predicted in catalogue order | Observed in positions 2, 4, 5 | Later positions by colour that can fit if roles vary |
|---|---|---|---|---|
| 1 · W-LG | p1 → p31 | 6, 9, 1 | 6, 9, 1 | 1 or 4 |
| 2 · RL | p7 → p37 | 7, 7, 0 | 7, 8, 0 | 2 or 5 after moving p7 |
| 3 · AB | p13 → p43 | 11, 3, 0 | 6, 7, 1 | 3 or 5 |
| 4 · W | p19 → p49 | 7, 9, 0 | 7, 9, 0 | 1 or 4 |
| 5 · RB | p25 → p55 | 12, 2, 0 | 8, 2, 1 | 5 |

### Where could the loose cord go?

The catalogue describes p7 as separated, with its position unclear. It carries a 2. Keep the other five in their recorded order, **1, 6, 1, 6, 0**, and try all six insertions. With the receiving row fixed, only **fourth or fifth** gives 7, 8, 0. Either way, p8 becomes the first cord of this group and **every group now begins with 1**.

| Position of the loose 2 | Prediction for p37–42 |
|---|---|
| First, as catalogued | 7, 7, 0 |
| Second or third | 8, 7, 0 |
| Fourth or fifth | **7, 8, 0** |
| Sixth | 7, 6, 2 |

Bonilla's transcription of Radicati places the 2 third. That gives the two balances in the opposite order. The catalogue explicitly warns that the order of p37–42 is difficult to determine. Interchanging p38 and p40 would put Radicati's placement back in contention. **The stronger inference is that the 2 goes inside the row.** The only other two complete matches in physical order are the first and fourth colours.

### What survives if the order is uncertain?

For each earlier row, reserve the first cord, taking p8 first in the loose group. Divide the remaining five numbers into two pairs and a single. Look for both sums and the single on **three distinct cords** among the five available in a later row. A repeated number needs two occurrences. Zero stands for no recorded value. This is a test of possible roles, without assuming that the pendants were physically moved.

There are nine possible links among the 25 forward pairs, shown in the last column above. **None of the 25 reverse pairs works.** Of 120 assignments using each later row exactly once, only two work throughout. One follows the colours exactly. The other exchanges W-LG and W, whose earlier five numbers are identical as unordered collections. Thus RL, AB and RB recover their partners even with the colour labels hidden. The physical order distinguishes W-LG from W.

Each same-colour pair has just one possible unordered triple. Here is one way to read the five steps.

| Colour | First balance | Second balance | Carried forward | What this requires |
|---|---:|---:|---:|---|
| W-LG | 6 + 0 = 6 | 6 + 3 = 9 | 1 | Catalogue order |
| RL | 6 + 1 = 7 | 6 + 2 = 8 | 0 | Place p7 fifth, or fourth with 2 + 6 |
| AB | 6 + 0 = 6 | 5 + 2 = 7 | 1 | Read blank p18 before p15–17 |
| W | 6 + 1 = 7 | 6 + 3 = 9 | 0 | Catalogue order |
| RB | 6 + 2 = 8 | 6 + 0 = 6 | 0 | Exchange the roles of p27 and p28, then p57 with p58 and p59 with p60 |

**The changes of order in the AB and RB readings are conjectures.** The catalogue records damage around p43–48 and says p57–60 came loose and were sewn to the backing. It gives no such justification for changing the order at p13–18 or p25–30. For RB the numbers 0 and 6 can also exchange roles in the last two output fields. Counting just the two unchanged pairs and the loose-cord solution gives **three of five**, conditional on the receiving order.

The result depends on setting one field aside consistently. Keeping the first two positions fixed also gives two complete assignments. Reserving the second instead of the first gives two as well, so the flexible comparison cannot identify the first cord's meaning. If any cord can be set aside independently in each row, **72 of 120** assignments work. Keeping p7 first and reserving it gives **none**. These are exploratory counts on a single khipu, with the colour cycle known in advance.

## From 369 to 359 and a possible 368

The article's note 17 reports 359 before losses and 367 or 368 after restoration. I get the following reconstruction without adjusting any quantity to the tribute assessment.

| First cords | UR087 | UR088 | UR089 | UR090 | UR091 | UR092 | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| Master CSV | 57 | 80 | 101 | 84 | 36 | 11 | **369** |
| Open Khipu Repository (OKR) | 48 | 80 | 101 | 84 | 36 | 11 | **360** |
| OKR with p8 first in the loose group | 48 | 80 | 101 | 84 | 36 | 10 | **359** |
| Also estimating two broken cords | 48 | 80 | 105 | 89 | 36 | 10 | **368** |

Only **UR087 p15** differs numerically between the files among all 133 first cords. The [earlier register study](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/n_santa_padron/informe.md) already identifies the discrepancy with Urton's appendix. Both files record a single knot at 15 cm. OKR gives it 1, consistent with the units at 15–16 cm on p16 and p18–20. P17 has its ten at 6 cm. The article's discussion on p. 13 also gives every first cord on UR087 a value of 1, though the UR087 bar in figure 3b appears above 1.

To estimate losses, require two equal, positive first-cord readings on either side and some surviving value in positions 2–6 of the central row. Where the centre has a positive first reading, this predicts **85 of 87** catalogue readings, or **39 of 41** after removing the uniform UR087. The exceptions are p7 on UR092 and p57 on UR090. The rows overlap, and long runs of identical readings make this an easy test.

* **UR090 p45** breaks at 15 cm. P39 and p51 carry 5 at 21.5 and 22.5 cm. This recovers the article's own estimate of **5** in note 10.
* **UR089 p171** breaks at 18 cm. P165 and p177 carry 4 at 19.5 and 21 cm. I would restore **4** here. That gives 359 + 5 + 4 = **368**. UR089 p67 also breaks early, but the whole row lacks recorded main values. It remains unresolved.

This is a route to the upper published estimate. It cannot establish what the authors counted in every case. The lower figure of 367 would need another choice. The alternative [UR090 grouping from p61](../santa-decimal-places/README.md) replaces a first reading of 4 with 6, adding two. An exact monetary identification would need independent evidence for the grouping, unit and date.

## Can a colour be read as a given name?

The [earlier order test](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/n_santa_padron/informe.md) tested whether people and cords appear in corresponding order. The authors of the 2018 paper allow for rearrangement by payment. **Here the people may move freely within the proposed halves.** I ask how many could fit even with the most favourable key.

My [counts from table 4](names.csv) use the two printed columns of each community on pp. 10–11, checked against the downloaded register transcription. I used the first given name after any title, including the first element of compound names, and treated *leon* at the ends of the Guauyan entries as part of the preceding person's name. I grouped forms of Pedro with Po, Miguel with Migl, Phelipe with Felipe, Alons with Alonso, and Domo and Donmingo with Domingo. I combined Xpual and Xpoval and kept the unusual Juco separate. Juo denotes Juan. These choices give 28 labels, 11 occurring once. Keeping Donmingo separate and distinguishing Xpual from Xpoval gives the paper's counts of 30 and 14. Its exact normalization is unknown.

On the cords I retain colour order and the distinctions between mixtures, spirals and changes along a cord. Removing lengths gives 33 codes, 17 occurring once. The paper reports 32 and 17. The most frequent codes are AB (20), W (19), YB (18) and RB (17). Even the weaker claim that every Juan used the same colour leaves **at least 14 of 34** without a place. Counting the two Juo Bapta entries separately would still leave at least 12.

For the stronger test assign at most one code to each name and at most one name to each code. For example, Juan occurs 20 times on the proposed recto side and 14 times on verso. AB has 12 recto and 8 verso places. Assigning AB to Juan could accommodate at most 12 + 8 = 20 people. Optimize these assignments jointly so no other name can reuse AB.

The separate [Santa names study](../santa-names/README.md) tests the match against shuffled registers and treats Juco as Juan. That gives 35 Juans, 27 distinct names and 10 singletons. I include this reading as well. The columns below differ only in name normalization.

| Maximum people accommodated out of 130 | 27 name labels | 28 name labels | 30 name labels |
|---|---:|---:|---:|
| Ignore the two halves | 105 | 106 | 107 |
| Respect the paper's two halves | **102** | **102** | **102** |
| Respect the halves, allow the best of all 528 mergers of two colour codes | 110 | 109 | 110 |

The last row gives the key even the freedom to merge physically dissimilar colours. These are ceilings on possible matches. **No individual is identified.** A contextual sign, several colours per name or a different population could evade the test.

There is a small positive result for table 3. Among all 20 ways to put three of the six communities on the recto side, **Namus, Cuyuchin and Ucore** give the highest ceiling, 102 against 101 for the runner-up, using the 28-label tally. I used note 21's exact sequence of attachment directions on UR090 and replaced loose p7 on UR092 with recto p8 of the same colour. This gives the published 63 recto and 70 verso. **UR090 p91** is verso in note 21 and recto in both catalogues. Using the catalogue direction gives a tie at 102 with Cuyuchin, Ucore and Cusca. That single discrepancy removes the lead.

## Reproduce

With both [pinned data files](../../data/README.md) in place, run from the repository root using Python 3.11 or later.

```sh
python studies/santa-register/readings.py
python studies/santa-register/limits.py
```

The scripts omit single-cord groups on UR087 and UR089 and follow note 9 on UR090, excluding p31, p38 and p63–66. They use the same 48, 9, 34, 17, 15 and 10 groups as the earlier register study. The matching script uses the auction algorithm and checks an upper bound for every optimum. For any set of nonnegative colour prices, a matching cannot exceed the total prices plus the sum of each name's best remaining score after prices. The script scales integer scores and verifies that this bound allows no additional person.

The most informative physical check would be independent evidence for the order of UR092 p7–12 and p37–42. The strongest documentary check would be a roster independently tied to one of the repeated colour sequences. I have used the local records only and have not examined the objects.
