AUDIT (visual, full) fy1-2, content hash afa411dcc776f0f4 (unchanged at end)

## Blocking
- none

## Findings
- [Minor] fy1-2-theory-1280-1 (NIST-4 photo) - the unit photo is about 160 px wide beside a narrow caption ("NIST-4-Kibble-vaaka Yhdysvaltain standardi-…"), left-aligned under the table; looks like an afterthought and is hard to read - fix: wider photo or place beside the paragraph on wide screens.
- [Minor] lesson.md pysahdy "Kaverisi kertoo kynän pituudeksi pelkän luvun 12" - the answer repeats the preceding paragraph almost word for word ("12 voisi tarkoittaa senttimetrejä, tunteja tai kilogrammoja") - fix: shorten the paragraph or make the answer a new step (what a valid result looks like).
- [Minor] fy1-2-fig-4-390 (conversion) - the three result rows ("s = 1,496·10^8 km", "= 1 AU", "valon kulkuaika t = 499 s = 8,32 min") are centred, so the equals signs do not align and "valon kulkuaika" is plain text mixed with maths - fix: align on "=" or show as three labelled rows.
- [Minor] fy1-2-sim-1280 date field shows "11/30/2026" in the Finnish page while the readout says "30.11.2026" - fix: lang/locale on the date input (shared component).
- [Minor] fy1-2 exercise 2-17 uses \textsf{l} for litre, text elsewhere upright serif - consistent within the task, but differs from the unit convention; confirm intended.

## Checked
Captures opened: contact-1, contact-5, fig-3-390, fig-4-390, theory-1280-1, theory-1280-3, sim-1280, stage-exercises-390-1, open-exercises-1280-2, open-exercises-L3-1280-4. Hero, fig 2 and fig 5 seen on contact sheet only. KaTeX, multi-line aligned blocks, tables and the opened solutions render cleanly; no clipping seen.

## Scores
illustrations 4 - consistent house style, labels LaTeX, prefix strip clear; only fig 4 alignment is loose
typography 5 - units upright with thin space, decimal comma, colon division, aligned chains
Finnish 4 - fluent and consistent terms; small repetition in the pysahdy answer
accessibility 4 - good alt text and structure; date locale and small photo are the only gaps
