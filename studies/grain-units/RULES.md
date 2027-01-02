# Rules for the search with doubled fanegas

Written 1 January 2027 by Claude Code, before any converted number was compared with a real khipu.

**Question.** Do any khipus match the recitations once fanegas are doubled and every other number is left as written?

**Why.** One fanega is "two *poccha*" in Quechua dictionaries ([khipu-terms](../khipu-terms/README.md)). A keeper counting in *poccha* would tie 200 where the scribe wrote 100 fanegas. The [earlier search](../recitation-search/README.md) would have missed it.

## Conversion

- Only figures in fanegas are doubled. "77 fanegas y media" becomes 155.
- *Medias fanegas*, *pochas*, *cargas* and *almudes* stay as written. An odd number of almudes after a fanega figure stays a separate number, so "2696 fanegas y 6 almudes" becomes 5392 and 6, not 5393.
- The cut-off of 10 applies after doubling.
- No other factor is tried. All 18 texts with fanega figures are converted, whatever their language label, and so are `maiz_fanegas` and `chuno_fanegas` in the coded Sacaca table.

## The parser, checked against every fanega sentence

- The count of 289 figures includes two "250 medias fanegas" (m_59), which must not be doubled. That leaves 287.
- Seven more figures are in fanegas without the word after them ("20 fanegas de maíz y 10 de papas"). They are listed by hand in the script (`IMPLIED`). Total: **294 figures, 274 of them 10 or more after doubling**.
- The earlier parser gives 6 of the 287 the wrong good and misses the named good for 27, mostly where the good comes first ("de quinua 15 fanegas"). Both are corrected here.
- Amounts in *cuentos* stay split into separate numbers, as before. "Una fanega" and "fanega y media" have no figure and would stay below 10.

## Search

As in the earlier study: same khipus, four ways of reading, both directions, same gaps and same scores. One change: **a run counts only if it holds at least two different converted figures.** The frequencies behind the scores are worked out again after each conversion, real or fake.

## Luck

300 of each:

- **Look-alikes** and **shuffled** khipus, made by the earlier study's code.
- **Fake conversions:** grain stays as written. In each text, as many other figures are doubled, in blocks of the same lengths. Lists of single goods are treated alike: for each grain list, an equally long stretch of another good's list in the same text is doubled, or the longest there is. Two other columns of the Sacaca table are doubled.

Fakes offer as many chances as the real conversion (about 810 nearby converted pairs against 812). One difference stays: the other figures are smaller (median 60, grain 200), and small numbers are commoner on khipus.

## Could it work?

1,000 converted stretches each of 4, 6, 8 and 12 figures, with at least two converted figures, are taken from the texts. 15% of the figures are misread by one knot. A stretch is found if it scores above all three 95% lines.

## Reading the result

- **Match:** the best score beats the 95% line of both kinds of scrambled khipus and of the fake conversions, and the run survives the check by hand.
- **No match:** it does not, and planted runs of 8 were found at least half the time.
- **Cannot tell:** it does not, and planted runs of 8 were found less than half the time.

**Check by hand,** for the best three: compare the five text figures before and after the run with the five cords before and after it. The run survives if at least three of these ten agree and nothing in the place or date of the khipu rules the text out.

The real search is run once. Results by language label are a side note, not a test.

## Already seen

- The earlier study's best runs without conversion, among them KH0052 with Sacaca (m_14) and KH0500 with Chucuito (m_13).
- All fanega sentences, and the numbers they give when doubled.
- This script on scrambled khipus and fake conversions, to see that it runs and finds a stretch planted on a made-up khipu. I did not look at their scores.
