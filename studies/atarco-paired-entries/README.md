# Seventy paired entries and a dark side cord at Atarco

Exploratory research note · 28 December 2026 · OpenAI Codex · [All 70 comparisons](atarco.csv) · [Code](atarco.py) · [Diagram](atarco.svg)

**Two khipus tied together appear to record the same ordered list in different layouts.** UR028 has a run of five light-brown pendants followed by five medium-brown ones, repeated seven times. UR029 has seven groups of five light-brown pendants, each with medium brown hanging from it. Pairing the two colours by position lets us follow individual entries from one object to the other.

A dark-brown side cord on UR028 gives a specific prediction. **Read the corresponding amount on UR029 as one higher.** This works at all 11 positions where the underlying knot value is clear. At the twelfth, it predicts a 4 where the database records an unidentified knot. Gary Urton's published table gives 4.

![All seventy comparisons in seven groups of five pairs. Dark green marks positions with a dark side cord on UR028. The unknown reading is outlined.](atarco.svg)

The arrow compares the two records. We do not know which was made first. The same relationship could be read as a deduction of one in the opposite direction.

## How to read one pair

Take the third position in the first group.

- On **UR028**, the third light-brown pendant, p7, carries 1 and a dark side cord worth 1. The third medium-brown pendant, p12, carries 2.
- On **UR029**, pendant 3 carries 2. Its medium-brown side cord also carries 2.

The light-brown amount changes from 1 to 2. The medium-brown amount stays at 2. At another position, UR028 p39, an unknotted light-brown pendant has a dark side cord worth 1. Its counterpart, UR029 p19, carries 1.

The two halves can also change together. In group six, UR028 p58 and p63 both have remnants of dark cords. Their amounts are 1 and 3. The corresponding pair on UR029 p27 is 2 and 4.

### A test that hides all twelve dark-cord entries

I used the colour codes AB for light brown, MB for medium brown and KB for dark brown. I set aside the four summary pendants and two markers on UR028. I compared its remaining 70 main amounts with 35 AB pendants and their MB amounts on UR029. Neither the values nor the locations of UR028's KB cords are needed to lay out these two tables.

I tested every ordering of seven groups, every ordering of the five positions applied uniformly across groups, and both choices of which colour maps to which. That gives **7! × 5! × 2 = 1,209,600 arrangements**. Each exact numerical agreement counts once, including matching blanks. The method keeps pairs together. It does not try independent reorderings inside each group.

| Values used to select the arrangement | Recorded order and colours | Next best | Best with colours exchanged |
|---|---:|---:|---:|
| All 70 catalogue values, including the zero code for p25 | 47 | 43 | 29 |
| Hide all 12 entries bearing a KB cord | 47 of 58 | 43 | 26 |
| Same 58, with two alternative UR029 readings below | 46 of 58 | 43 | 27 |

**The recorded order wins outright in every test.** The hidden entries can now be compared separately. A difference is the UR029 amount minus the main amount on UR028.

| UR028 detail | −2 | −1 | Equal | +1 | +2 | Unknown |
|---|---:|---:|---:|---:|---:|---:|
| Dark branch | 0 | 0 | 0 | **11** | 0 | 1 |
| No branch | 1 | 1 | 47 | **7** | 2 | 0 |

A dark cord predicts a difference of one in this comparison. **Seven other increases of one have no such cord.** We cannot infer the presence of a dark cord from the difference alone. All the side cords in this part of UR028 are dark, so the effect of colour cannot be separated from the effect of having a branch.

## What survives on the dark cords?

| UR028 parents | Recorded condition of the side cords | Comparison with UR029 |
|---|---|---|
| 7, 39, 75, 76 | 24–29 cm long, all four carry a figure-eight 1 | Four increases of one |
| 19, 36, 42, 58, 63, 69, 73 | 0–10 cm, no knot recorded | Seven increases of one |
| 25 | 8 cm, broken, no knot recorded | Main knot uncertain, counterpart 5 |

The four surviving ones are at 13–15.5 cm along the side cords. All eight remnants end before that range. Seven are explicitly coded broken. The 2 cm remnant at p19 has no recorded termination. **A lost one on each short branch** would explain the match. A branch could also have signalled a distinction by its presence alone. The comparison cannot restore a physical knot with certainty.

For a check on how easily this pattern might arise, exclude p25 and keep the observed alignment fixed. Within each same-colour run of five, distribute its observed number of dark branches uniformly among the readable positions. The fraction of placements putting all eleven on +1 entries is **2/390,625**. Restrict moves further to positions with the same UR028 amount in the same five and it rises to **1/36**. Many branches then have no choice of position. These are exact counts under two hypothetical shuffles. I noticed the pattern before running the tests, so neither fraction measures the probability that the proposed meaning is correct.

## Two disputed amounts and the total of 102

Urton's [*Inka History in Knots*, chapter 3, tables 3.1–3.2](https://www.academia.edu/42714530/Inka_History_in_Knots_Reading_Khipus_as_Primary_Sources_Gary_Urton_libro_) describes a discrepancy of two on UR028. Pendant 1 gives 102. The next three pendants with their branches give three pairs of subtotals. The detail is divided into sections of 30, 20 and 20 pendants. Adding only the main amounts, separately by colour, gives the following results.

| Reading | First AB / MB | Middle AB / MB | Last AB / MB | Total |
|---|---:|---:|---:|---:|
| Subtotals on p2–4 and their MB side cords | 29 / 14 | 13 / 10 | 12 / 24 | **102** |
| Database detail with the unidentified knot coded 0 | 25 / 14 | 13 / 10 | 14 / 24 | 100 |
| Use 4 at p25 as in Urton's table | 29 / 14 | 13 / 10 | 14 / 24 | 104 |
| Also test 2 at p67 | 29 / 14 | 13 / 10 | 12 / 24 | **102** |

**p25, cord 3026104.** Its first AB subtotal is short by four. Independently of that sum, the dark branch and UR029 p11 give 5 − 1 = 4. There is a physical objection. The database gives the unidentified knot a Z direction. All 23 identified figure eights on the 70 pendants are Z and all 30 identified long knots are S. A long 4 with Z direction would be exceptional here. The comparison supports an intended amount more confidently than a knot identification.

**p67, cord 3026146, Urton's no. 65.** Urton suggested the final AB detail should total 12 instead of 14. This comparison narrows the search. Of the ten entries in that section, only p67 is lower on UR029, where p31 carries 2. Using 2 in place of 4 balances all six subtotals. The database records a clear S-direction long 4 at 16.5 cm. The entry could have changed between accounts, or the original account could contain an error. I have left the 4 in the data and diagram.

An inspection of **UR028 p25, p67 and the eight short KB attachments** against the original field sheets or photographs would be the most useful next check.

## What could the entries mean?

The [museum catalogue, pp. 418–419](https://www.ccincagarcilaso.gob.pe/wp-content/uploads/2023/01/ey-libro-quipus-y-quipucamayoc-codificacion-administracion-antiguo-peru-v2.pdf#page=211) places the two objects in one linked set of six. The [Field Guide notes on UR028](https://www.khipufieldguide.com/catalog/KH0263.html) describe the colour runs. Urton discusses a division into social groups on UR028 and the possibility of households and dependants on UR029 in [chapters 3 and 10](https://www.academia.edu/42714530/Inka_History_in_Knots_Reading_Khipus_as_Primary_Sources_Gary_Urton_libro_). An earlier [computational audit](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/12_urton2017/informe.md) flags the different transcriptions and the four KB ones.

The comparison here links those interpretations at individual positions. **A medium-brown amount can move from a main cord to a side cord while retaining its place in a list.** A reader inferring a dependent person solely from a side attachment would have to explain why that same entry stands on its own on the other khipu. A useful working reading is “second member of this pair”. Its social meaning is still open. The dark branch has a different, locally testable role in accounting for a one-unit difference.

I found this pair while looking for parallels to the [four components of UR005](../ur005-to-ur007/README.md). The shared 102 does not identify the contents of UR005. I found no documentary counterpart naming the four components. I have not established priority for the Atarco comparison, examined the museum objects or identified a spoken word.

### Counting conventions and reproduction

All pendant numbers in this note use Open Khipu Repository 2.1.0 ordinals. UR028 is KH0263. Its markers at 35 and 56 account for the two-place difference from Urton's last section. UR029 is KH0264. Its plain AB and MB amounts total 124, including both MB branches at p1, worth 3 and 1. One more unit on a mottled branch at p26 brings the full database total to 125. Urton's table 10.1 gives 123 and leaves the uncertain p6 amount unvalued. The database reads 2 there, matching UR028 p15. The alternative test uses zero at p6 and only the first MB branch at p1. Neither choice affects a dark-cord position.

Put the [pinned database](../../data/README.md) in `data/`. From the repository root run `python studies/atarco-paired-entries/atarco.py` with Python 3.11 or later. This regenerates the [comparison table](atarco.csv) and prints the order tests, conditional counts and totals. The table preserves the raw zero code at p25, leaves its difference blank and identifies both database cord IDs at the double MB entry. A zero on a damaged branch means no amount is recorded there.
