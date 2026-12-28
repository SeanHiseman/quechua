# A recurring middle row and a possible lost 2 in the Berlin accounts

Exploratory research note · 28 December 2026 · OpenAI Codex · [Code](berlin.py) · [Paired amounts](pairs.csv) · [Figure](rows.svg)

**One row in every three behaves differently across two related khipus.** Each time, the second amount is smaller on UR232 than on AS175, and the third is larger. This identifies all seven middle rows and none of the fourteen outer rows. A comparison of the totals also suggests a reading of **32** on a broken pendant that now carries 30.

I started by testing the [dark-cord observation at Atarco](../atarco-paired-entries/README.md). That rule failed outside its original setting. The Berlin result came from looking at where the amounts differ instead.

## What was already known

[Marcia and Robert Ascher's notes 2 and 5 on AS175](https://www.khipufieldguide.com/catalog/KH0192.html) describe seven sets of three groups on either side of three central groups. Extra space separates sets. They propose adding corresponding fields across the seven first rows, the seven middle rows and the seven last rows of the final section. The targets are the three central groups.

[Maria Contreras](https://arxiv.org/abs/2612.08613) identified a close numerical correspondence between AS175 and two other Berlin records. I use her [published arrangement](https://github.com/Disentangle-Lab/khipu-semantic-alignment/blob/22b5a2c9607c1ab2dd4614360a6cf4ec9978a517/EXPLORATORY.md). AS175 groups 1–21 correspond to UR233. Groups 25–45 correspond to UR232. These are proposed numerical links. The catalogue gives different provenances for AS175 and the other two. There is no assumption that they were physically tied together or that one was made first.

## How to identify a middle row

Treat a group of five entries as a row. On UR232 set aside the unknotted fourth cord of each group to put the five fields in the same order as AS175. Count only the knots on each main pendant. Number the 21 aligned rows from 1.

![Differences on the second and third fields of every aligned row. All seven middle rows have a smaller second amount and larger third amount on UR232.](rows.svg)

For example, **row 5** pairs AS175 group 29 with UR232 group 5. The second amount goes from 6 to 1 and the third from 75 to 98. In the row before it, 7 becomes 2 but 80 stays 80. In the row after it, 7 becomes 17 and 40 stays 40.

The seven middle rows have differences of **−1, −5, −7, −3, −1, −5, −20** in the second field and **+10, +23, +12, +22, +10, +12, +16** in the third, taking UR232 minus AS175. The amounts do not balance as a transfer between two fields. The total decrease is 42 and the increase is 105.

- I checked ten pairs of fields, four possible combinations of strict increase or decrease, and three positions within the set. Of those 120 patterns, this one scores seven. The next best scores two. On the other half of AS175 paired with UR233 the best scores two.
- Excluding any row with a broken cord in either of the two fields on either object leaves six middle rows and ten outer rows. The rule still selects all six and no others.
- In the first row of a set the second amount never rises. In the last it never falls. The second field alone leaves ties and cannot distinguish the first row from the middle.

This suggests the same position in successive sets has a recurring function. It gives us a way to recognise that function across differently coloured records. We do not know whether it corresponds to a social group, a time period, a commodity or some other distinction.

## Can the totals recover the arrangement?

I applied the Aschers' addition rule to the **other** object, UR232. For each field, add rows 1, 4, 7, 10, 13, 16 and 19 for the first summary. Start at row 2 for the second and row 3 for the third. Compare with AS175 groups 22–24. Bold indicates an exact agreement with the central amount.

| Rows used | Source | Field 1 | Field 2 | Field 3 | Field 4 | Field 5 |
|---|---|---:|---:|---:|---:|---:|
| First | AS175 group 22 | 77 | 35 | 268 | 200 | 136 |
| | AS175 detail | 89 | 78 | 266 | **200** | **136** |
| | UR232 detail | — | **35** | **268** | — | — |
| Middle | AS175 group 23 | 108 | 36 | 445 | 250 | 96 |
| | AS175 detail | 109 | 78 | 430 | **250** | **96** |
| | UR232 detail | 109 | **36** | 535 | **250** | **96** |
| Last | AS175 group 24 | 75 | 66 | 335 | 86 | 192 |
| | AS175 detail | 84 | 57 | 425 | 140 | **192** |
| | UR232 detail | 76 | 77 | **335** | 140 | 212 |

The AS175 detail line gives raw catalogue sums. For UR232 a dash withholds the entire subtotal. Pendants 1 and 41 are broken and unknotted. Row 19 has one fewer cord, so its final field is left open. The first field-2 sum includes a 2 on broken pendant 20. The stricter test below also withholds that sum. The totals in the last row of field 4 disagree by 54 even though both sets of detail give 140. A complete copy of the summaries would be a poor description of either record.

### Two ways to scramble the order

1. **Keep the seven sets intact.** Permute the three rows independently within every set. Of 279,936 arrangements, only the recorded one gives six exact UR232 subtotals. Excluding every broken cord gives five and a 14-way tie for first.
2. **Ignore the sets.** Sort 21 whole rows into three labelled groups of seven in any way, ignoring order within a group. There are 399,072,960 possibilities. Sixteen tie the recorded six matches and none do better. With the stricter damage rule, 364 arrangements tie the recorded five and 11 do better.

Among the first 16, three put the seven rows with the two opposite changes in the middle group. Only the recorded grouping also keeps field 2 from rising in the first group and falling in the last. For this combined check the script ignores the two-field clue wherever either comparison involves a broken cord. This leaves just the recorded grouping even among the 375 groupings at or above five in the stricter test.

The search scores every subset of seven against each summary, then skips combinations whose upper bound cannot reach the recorded score. The counts describe alternatives under fixed rules. **The direction rules were found on these records** and share data with the sums. Their combined uniqueness is exploratory. It does not give a probability of a chance discovery.

## A possible missing 2

**AS175 pendant 167** has three overhand knots worth 30 beginning at 19.5 cm. The pendant is broken at 27 cm. Its neighbours in the same row have units at 26.5 and 29 cm. There is room for a units knot to have been lost.

The other six entries in its field are 70, 80, 6, 29, 36 and 15. They add to 236. The summary requires 268, leaving **32**. UR232 p57 has 30 at 18.5 cm and a long knot worth 2 at 27 cm, giving exactly **32** at the corresponding position. Another broken pendant in this sum, AS175 p182, already agrees with UR232 at 29.

I checked every unequal AS175 subtotal by substituting one corresponding UR232 value at a time. Only two substitutions close the gap. The second case illustrates why the arithmetic needs a physical check.

| AS175 pendant | Recorded | Implied by subtotal | UR232 counterpart | Check |
|---|---:|---:|---|---|
| 167 | 30 | 32 | p57, 32 | A lost units knot is plausible. |
| 132 | 108 | 18 | p15, 18 | The pendant is intact. Its upper knot at 15 cm lies near the local hundreds, while nearby tens occur around 20–22 cm. Keep both readings visible. |
| 217 | 140 | 155 | p116, 156 | A failed prediction. Restoring a units knot alone cannot supply 15. |

The proposed 32 relies on the other six values and the summary being accurate. I have not seen the original objects. The [data table](pairs.csv) retains all original amounts. A close view of AS175 p167 around the break, alongside p165 and p169, would help test whether any part of a lower knot survives.

## Does the Atarco dark cord travel?

On [UR028](../atarco-paired-entries/README.md), a single dark-brown subsidiary cord predicted a one-unit difference from the paired account at all eleven readable positions. I searched the full database for ten consecutive main pendants coloured AB five times and MB five times, with at least one pendant bearing a single plain KB child that has no children. Only UR028 qualifies. That leaves no direct replication of the complete pattern here.

A broader test asks whether a lone KB branch predicts the same difference in other aligned accounts. For this test take the parallel amount **minus** the main amount on the object with the KB branch. Skip any comparison where either main cord is marked broken.

| With KB | Parallel | Usable | Equal | Differences other than zero | Exactly +1 |
|---|---|---:|---:|---|---:|
| UR233 | AS175 | 10 | 8 | −1 twice | 0 |
| UR232 | AS175 | 7 | 5 | −2 and +2 | 0 |
| UR122 | AS038 | 2 | 2 | None | 0 |

All 19 Berlin KB branches are short and broken. Two UR232 comparisons drop out because a main pendant is also broken. The intact KB branches on UR122 p2 and p8 carry 12 and 10. Their main amounts, 2,283 and 2,667, match AS038 p20 and p26 exactly. [Andrés Chirinos described this partial copy](https://www.academia.edu/43299408/Quipus_del_Tahuantinsuyo_2010_) in 2010. The comparison pairs the first 18-pendant group on UR122 with the second on AS038, including the shared opening amount of 15,652.

The result limits the claim. **A dark side cord by itself is insufficient to read “one additional unit”.** The relationship at Atarco may depend on the local layout, the kinds of accounts compared or the amounts once present on damaged branches. Even reversing the comparison produces only two one-unit hits here.

## Reproduce

Place the [pinned Open Khipu Repository database](../../data/README.md) in `data/` and run `python studies/berlin-three-rows/berlin.py` from the repository root with Python 3.11 or later. The script prints the tests and regenerates [pairs.csv](pairs.csv). The diagram takes UR232 minus AS175, so its signs are the reverse of the CSV column `parallel_minus_value`, used for the KB test.

AS175 is KH0192, UR232 is KH0469, UR233 is KH0470, UR122 is KH0362 and AS038 is KH0049. The UR233 comparison uses successive six-cord blocks, omitting the third position and leaving the first field of AS175 group 1 unpaired. The CSV lists 104 observed pairs on each Berlin comparison and 18 on the partial copy. I cross-checked the main amounts against the [Field Guide compilation](../../data/README.md). The two datasets have shared sources.
