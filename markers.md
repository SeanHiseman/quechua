# Where a khipu branches, and what its colours can tell us

Exploratory research note · 26 December 2026 · Analysis and writing by OpenAI Codex · [Code](markers.py) · [Reproduce](#reproduce)

**Can you tell what a cord will do before looking at its knots?** On UR058, colour separates two kinds of quantities even when they change places. On UR093, a colour change picks out a place where the record branches. The two objects use different conventions.

The method borrows a question from Alice Kober's [work on Linear B](https://assets.cambridge.org/97811084/94724/excerpt/9781108494724_excerpt.pdf#page=7). Which features stay fixed when other elements in a repeated sequence vary? In a khipu, the answer might identify a field in an account, a way to find one's place, or a construction practice. Neither result identifies a spoken language, word or sound.

A **pendant** hangs from the main cord. A **subsidiary** hangs from a pendant and can itself carry more cords. For example, p7s2 means the second subsidiary of pendant 7. A hyphen joins two or more colours twisted together. A slash separates successive stretches of a cord, starting at the attachment. See the [Field Guide's illustrated key](https://www.khipufieldguide.com/guidebook/KhipuSigns.html). Positions below follow catalogue order. The original reading direction is unknown.

## 1. The same two quantities change places on UR058

Consider two pendants. The table shows only the two relevant subsidiaries on each.

| Piece and pendant | Earlier subsidiary | Later subsidiary |
|---|---|---|
| A, p7 | s1 · plain PR · **2** | s2 · twisted KB-W · **20** |
| B, p39 | s3 · twisted KB-W · **20** | s5 · plain PR · **2** |

Across **all 19 pendants** with a positive PR reading and a positive KB-W or LK-W reading, PR is the smaller number every time. It appears earlier on 6 and later on 13. Thirteen pairs come from A and six from B. A reader could use colour to find a kind of quantity even if it moved. Relative order alone would miss at least six cases.

The [Field Guide entry for KH0294](https://www.khipufieldguide.com/catalog/KH0294.html) suggests that UR058A and [UR058B](https://www.khipufieldguide.com/catalog/KH0295.html) may be two parts of one khipu. I treat them as one case. The [earlier corpus study](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/11_rosetta/informe.md) already flags the abundance of round numbers on both. The additional observation is how tightly that distinction follows **which colours are used**, down to cords attached to the same pendant.

### All occurrences, including blanks

These four codes were selected after inspection. They cover 95 of the 299 direct subsidiaries on A and B. The colour names follow the Open Khipu Repository (OKR) colour table. A blank means no recorded knot total.

| Code | A + B | Carry further cords | Blanks | Positive readings |
|---|---:|---:|---:|---|
| AB-W · light brown and white | 15 + 4 | **18/19** | 18 | One 1 |
| KB-W · dark brown and white | 25 + 11 | 0/36 | 7 | 29 multiples of ten |
| LK-W · black and white | 9 + 4 | 0/13 | 1 | 12 multiples of ten |
| PR · deep reddish brown | 19 + 8 | 0/27 | 2 | 25 values from 1 to 6 |

All 41 positive dark-and-white readings use single knots only. All 25 positive PR readings use long or figure-eight knots. The knot shapes distinguish the two sets even if some decimal readings change. Knot type helps determine those values, so it is one line of evidence. A's p16s1 is the sole AB-W without children. A's p56s1 is the sole AB-W with its own positive reading, and its end is tied to one of its children. All 15 AB-W examples in A are first subsidiaries. In B all four occur in positions 3–5 and still branch.

**The rule breaks nearby.** Among the other four records labelled Playa Miller #6 in OKR, KH0373 has four KB-W subsidiaries reading 2. On KH0268 six PR subsidiaries read 100–800. Colour may identify a local category whose usual quantities differ in size. These examples make a fixed translation such as “PR means units” untenable.

## 2. Six possible sections on UR093

The [museum catalogue, quipu 33, pp. 360–361](https://www.ccincagarcilaso.gob.pe/wp-content/uploads/2023/01/ey-libro-quipus-y-quipucamayoc-codificacion-administracion-antiguo-peru-v2.pdf#page=182) describes 223 pendants in 12 groups separated by gaps, with unknown provenance. I use the individual group assignments in OKR. The catalogue's approximate group sizes differ from those counts. The [Field Guide](https://www.khipufieldguide.com/catalog/KH0329.html) identifies UR093 as KH0329.

The [prior detailed analysis, especially §§3.3–3.6](https://github.com/dariodemh/quipus/blob/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/ds/k_UR093/informe.md) describes the six deep branches. At each, a pendant's first subsidiary carries eight more cords. Together they account for all 48 cords at that depth. **The proposed new connection is between those branches, colour transitions and the boundaries of six longer sections.**

| Proposed section | Recorded groups | Length | White to twist | Deep branch | Steps apart | Pendant(s) reading 2 in last two places |
|---|---|---:|---|---|---:|---|
| 1–38 | 1–3 | 38 | p29 · W/MB-AB | p32 | 3 | p38 |
| 39–76 | 4–5 | 38 | p67 · W/MB-AB | p70 | 3 | p75, p76 |
| 77–115 | 6 | 39 | p106 · W/RB-AB | p108 | 2 | p114 |
| 116–149 | 7–8 | 34 | p138 · W/0B-AB | p141 | 3 | p149 |
| 150–189 | 9–10 | 40 | p180 · W/AB-MB | p182 | 2 | p188, p189 |
| 190–223 | 11–12 | 34 | p213 · W/MB-AB | p214 | 1 | p223 |

Three ways of locating the boundaries agree.

1. **Follow the branches.** End a section at the end of each recorded group with a deep branch. This selects groups 3, 5, 6, 8, 10 and 12.
2. **Read only the knots near each group end.** Of the 29 pendants reading 2, those in the last two places select exactly those six groups. The last place alone selects five and no others. The last three places select all six plus three others. The result depends on the window.
3. **Use only the group sizes once six is specified.** Of the 462 ways to join 12 whole groups into six consecutive sections, the table gives the unique smallest difference between longest and shortest sections. Its spread is 6 pendants. The next best spread is 26. The number six came from the branches. This comparison does not establish the intended number of sections on its own.

### What would a reader see?

Only six pendants have exactly two recorded stretches with plain white followed by two colours twisted together. In all six cases, a deep branch follows within three pendants in the same recorded group. Every twist includes light brown (AB), though the search allowed any pair. At the branch itself, the first subsidiary is also a two-colour twist, this time including white. Only seven of 956 direct subsidiaries have a twisted colour code. All seven are first subsidiaries among 121 pendants with subsidiaries. The exception without a further branch is p196s1.

The opposite construction, a two- or three-colour twist followed by white, occurs at p38, p149, p189 and p223. All four are group ends reading 2. The other two sections have a plain white 2 at p76 and p114 respectively. In section three p114 comes one place before the last pendant, p115, which reads 1.

Two weaker clues are worth checking against the physical record. Five sections have a reading of at least 20 in the first two positions (p2, p40, p117, p151, p190). The exception starts with two broken cords. One more such value occurs at p209. Also, all five pendants with three recorded colour stretches and a value of 10 occur one per section in sections 2–6 (p59, p96, p131, p172, p207). Some stretches have incomplete colour labels. No missing values were filled in.

### How easily can the colour pattern arise?

* Keeping the six cue spacings intact, slide them together around a circle of 223 positions. Only the original alignment puts a cue one to three places before every branch.
* Keep one cue in each of the six branch groups. If it can fall uniformly on any pendant with two colour stretches in that group, 1 in 1,920 placements works. Restrict the choices to two stretches starting with white and **1 in 6** works. The extra information in the twist itself is therefore uncertain.
* Across the other 610 OKR records with pendants, the same white-to-twist rule selects six pendants on five records. **None** has a deep branch one to three catalogue positions later. For the end rule, 104 other records have eligible groups both with and without a deep branch. The rate of a 2 near the end is higher in branch groups on 14 records, lower on 25 and tied on 65. Eligible groups have at least three pendants and consecutive within-group numbering from one.

These comparisons describe the observed layout. I explored many colours, positions, quantities and objects before selecting these rules. The fractions are **not** significance tests, and the repeated sections may come from a single production process.

## How to challenge these readings

A repeated form for administrative entries could produce both patterns without encoding speech. A maker could also use a different cord to support more attachments. One test would be to have a second observer mark colour changes on the original UR093 with the branching cords hidden, then check the six locations above. The recording notes flag a repair at p29 and uncertain subsidiary order at p213. The recorded p29 colour change is at 9.5 cm and the repair at 14.5 cm. Excluding p29 leaves five matching cues and one uncovered branch.

For a linguistic interpretation, a stronger find would be a repeated group of signs that changes systematically with independently identified names or actions while the quantities stay fixed. These results give specific positions to compare if a parallel record becomes available. They do not establish that the khipus represent Quechua or an unidentified language.

## Reproduce

Save [markers.py](markers.py) alongside the same two [pinned inputs and checksums](README.md#reproduce) used for the Ica study. Run `python markers.py` with Python 3.11 or later. No packages are required.

The script reads [OKR 2.1.0](https://raw.githubusercontent.com/khipulab/open-khipu-repository/1b9c8661f277c3764c7e3ec9935eeac3fbbe5970/data/khipu.db), follows `pendant_from`, orders colour ranges by start position and sums only each cord's own recorded knot values. It checks [the 689 corpus master CSV](https://raw.githubusercontent.com/dariodemh/quipus/867b59078ca5014e2f3255983ee1936c08bab9b6/analisis/36_corpus_maestro/maestro_cuerdas.csv) for UR093 group membership, cue positions, branch parents and all positions reading 2, and for all 95 selected UR058 subsidiaries' colours, values and branching. It allows reversed order of twisted components and treats missing OKR totals as zero only for the CSV comparison. The two sources share underlying observations. I could not verify the observations against an independent physical transcription.
