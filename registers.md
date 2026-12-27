# How much is one group of knots worth?

Exploratory research note · 27 December 2026 · OpenAI Codex · [Code](registers.py) · [Reproduce](#reproduce)

The search began with the four values 10, 20, 30 and 40 on [UR113 in Nazca](nazca.md). It led to a testable colour prediction there and two possible numerical revisions on UR058B in Arica. The case for the numerical revisions is stronger than the case for interpreting their sums as days.

## Nazca · A repeated pair and a missing colour

In the Open Khipu Repository (OKR 2.1.0), only UR113 p150 and p151 have all four amounts among their direct attachments. No restriction on order, number of other attachments or state of preservation went into this search. There is no second object here to supply a name for the four amounts.

But two of the values recur together a third time. **White 10 and light brown 20 occur together as direct attachments only on p150, p151 and p154** across the same corpus. The 20 moves from second to fourth position and back. In contrast, the two 30s are on different colours. On the next three rows the final dark brown changes from 40 to 30 and then 10.

| Pendant | Child 1 | Child 2 | Child 3 | Child 4 | Child 5 |
|---|---|---|---|---|---|
| 150 | **W 10** | **AB 20** | AB:W 30 | AB 4 | KB 40 |
| 151 | **W 10** | RB 30 | RB 3 | **AB 20** | KB 40 |
| 152 | W 3 | AB 10 | RB-AB 1 | RB 10 | KB 30 |
| 153 | GG blank | YB 10 | RB 20 | AB-RB 2 | KB 10 |
| 154 | **W 10** | **AB 20** | RB-AB 3 | **? 10** | KB 10 |

W is white, AB light brown, RB moderate reddish brown, KB dark brown, GG greyish green and YB light yellowish brown. A hyphen denotes twisted colours, a colon mottling. See the [Field Guide’s key](https://www.khipufieldguide.com/guidebook/KhipuSigns.html). A blank means no recorded knots.

**Prediction for a fresh examination.** The fourth attachment of p154 (cord ID 3024529, 28 cm) may be plain **RB**. On both p152 and p157, the second through fourth attachments read AB, RB-AB, RB. On p154 the first two members of this sequence survive in the colour table and the last entry is absent. The local Field Guide worksheet also leaves its colour blank. The reversed twist on p153 has different neighbours, so I would restrict the prediction to this exact sequence. There are only two complete examples.

The twisted AB/RB cord carries 1, 2 and 3 in successive rows even as it changes position. It carries 3 again on p157. These values also contribute to the units digit on p152–154. On p152, 3 + 1 gives 4. On p153 the units agree at 2, but the attached total is 42 against 52. On p154 the units agree at 3. There is no need to assume an ordinal or a word.

One counterweight to [reading p150–151 as 104 and 103](nazca.md) is that all twelve parents in the catalogue group p150–161 add to exactly 500 as recorded. Changing just those two gives 680. I have no independent control total for this group. The two readings therefore remain alternatives. There is no firm basis for calling these categories people, goods or payments.

## Arica · Equal numbers in different places

The [previous colour comparison](markers.md) examined two possible parts of a single khipu, UR058A and B, museum 23284 A/B. The [catalogue note](https://www.khipufieldguide.com/catalog/KH0294.html) explains the proposed connection. This time I asked whether even two **identical** recorded amounts occupy different positions.

Select a pendant with exactly one knotted dark brown/white or black/white twist (KB-W or LK-W) and one knotted plain medium grey or brownish grey (MG or GA). Other attachments are allowed. In **18/18 pairs on A and 7/7 on B**, the first cluster on the dark twist is closer to the attachment point. Adding the attachment offsets preserves all 25 comparisons. Nine pairs have equal recorded values.

| Example | Dark twist | Grey |
|---|---|---|
| A p7 | 20 at 5.5 cm | 20 at 11.5 cm |
| A p13 | 30 at 6 cm | 30 at 9 cm |
| B p10 | 20 at 5 cm | 20 at 9.5 cm |

The dark twist also comes first in catalogue order in all 25 cases. These features are confounded. It is possible that two fields used different positions, or that some entries differ by a power of ten. I have left the isolated groups unchanged.

### A physically distinct branch

Pendant 45 on B (KH0295, ID 3025556) is exceptional. The catalogue describes a knot fastening it to the main cord. **All 37 single overhand knots in its tree are recorded in direction Z.** Elsewhere on B the count is 206 S and one Z. On A it is 224 S and no Z. This compares knot direction within one knot type. It does not establish who made the branch or when it was attached.

There are two cords here where the catalogue counts two widely separated clusters of single knots as tens, followed by units. On other attached cords in OKR with two such clusters and a units knot, **275 of 297** use hundreds then tens, 14 use tens twice and 8 have other assignments. The local measurements also point to hundreds.

| Cord | Cluster starts (cm) | Recorded reading | Proposed reading |
|---|---|---|---|
| p45s1s1 · 3025725 | 2, 7.5, 13 | 30 + 30 + 6 = 66 | **300 + 30 + 6 = 336** |
| p45s5 · 3025722 | 3, 8, 15 | 10 + 80 + 1 = 91 | **100 + 80 + 1 = 181** |

No knots need to be added. The two neighbouring 79s have their tens at 7 and 8 cm and units at 13 and 14 cm. The 47 and 38 have tens at 8 and 8.5 cm. Both proposed hundreds sit well above that band. Both cords have knotted ends. The [decimal convention](https://www.khipufieldguide.com/guidebook/Introduction.html) and these local comparisons are the reasons to test the changes.

## Do the two sets record years?

![The first three attachments have paired children. The next four have a grey child each.](arica.svg)

The two sets are separated by the measured attachment positions on p45.

* **At 2.5 cm** three blank white cords each carry two children. The two positive brown entries give **336 + 18 = 354**. The white entries give 79 + 4 = 83. The middle pair has no recorded knots. Combining both columns gives 437.
* **At 5 cm** the four alternating white and brown parents give **79 + 181 + 47 + 38 = 345**. Their four grey children give **5 + 7 + 3 + 5 = 20**. Adding both levels gives **365**. The first grey child has a ravelled end. The other three have knotted ends.

Twelve [mean lunar months of about 29.53 days](https://science.nasa.gov/svs/supermoon-2014/) and a [solar year](https://aa.usno.navy.mil/faq/leap_years) round to 354 and 365 days. This makes the pair worth checking. **A calendar is a weak hypothesis.** It requires selecting the brown column in one set and adding two levels across all colours in the other. There is no identified sequence of twelve months here. The 11-day difference follows from the two totals and adds no independent evidence.

Three checks limit the interpretation.

1. **Different arithmetic.** With the proposed readings, subtracting the grey amounts gives 325, ignoring them gives 345 and adding gives 365. With the catalogue readings the corresponding results are 235, 255 and 275. The catalogue also gives a striking near-equality in the first set, brown 84 against white 83. Neither a balanced account nor a calendar can be selected by attractive totals alone.
2. **Rearrangements.** Keep the four grey entries fixed. Exchange the eight positive main amounts within their recorded colours. Choose two of the four brown and two of the four white entries for the first set, leaving the others for the second. Two of 36 labelled allocations retain both target sums. Preserve the number of digits in each colour and set as well, and two of twelve do. The repeated 79 accounts for the two equivalent choices. Every arrangement giving 365 in this test also gives 354. The hits are dependent.
3. **Corpus search.** On every pendant, take each consecutive run of at least two direct attachments at the same recorded position. Test the sum of direct children, grandchildren, both levels together, and each single recorded colour code among grandchildren. Require at least two positive contributions. Across 1,790 runs with 1,835 distinct totals counted within runs, neither target appears with the unmodified readings. Reinterpreting the leading cluster on all 36 qualifying cords with tens twice produces just these two hits. I chose the targets and the search after seeing p45. This measures how unusual the result is under this procedure, with no correction for other possible searches.

### What would distinguish the readings?

The strongest check would be a fresh transcription of the entire p45 tree with the expected sums hidden. Record the heights and directions of the knots, the branch points and the two unknotted cords in the middle pair. A second record showing whether grey children are already included in their parents could settle the addition question. A calendar interpretation needs separate evidence of timekeeping, such as recurring month boundaries or an independent dated account.

## Reproduce

Put [registers.py](registers.py) beside [khipu.db from OKR 2.1.0](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db) and run `python registers.py` using Python 3.11 or later. The [database checksum](README.md#reproduce) is unchanged. The script opens it read-only. The [diagram](arica.svg) shows connections in catalogue order, with the two proposed readings marked. It is not to scale.

The colour tests use one recorded colour row per cord. The decimal test requires exactly three clusters, the first two each containing one to nine single knots, the last a single long or figure-eight knot with a value of 1–9. The alternative multiplies just the first cluster by ten where both upper groups were assigned tens. The script retains the catalogue values for comparison. I have not inspected the original objects or established priority.
