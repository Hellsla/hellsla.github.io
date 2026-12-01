# fy1-1 (fi) visual audit, lesson

CONTENT-HASH: 0b14d45a02a7a7b2 (same at start and end)

## Critical
none

## Major
none

## Minor
- [Minor] lesson.md:327 — straight quotation marks `"kuinka monta kertaa suurempi"`; capture `example-390-1` (stage 2/7) shows them as straight marks. Finnish uses `”…”`. Fix: `Kysymys ”kuinka monta kertaa suurempi” on jakolasku`.
- [Minor] lesson.md:327 (Ydinajatus, "Havaittava maailmankaikkeus", "Atomi…" and "Aurinkokunnan reuna" paragraphs) — a few quantities stay outside maths, against the 2026-11-01 rule: "13,8 miljardin vuoden", "93 miljardia valovuotta", "$10^{5}$ valovuotta", and range numbers split from their unit in `$2000$–$100\,000\,\text{AU}$:n` and `$20$–$25\,\text{km}$`. Untouched reviewed text, so Minor. Fix: put each number with its unit in one formula, e.g. `$2000\,\text{AU}$–$100\,000\,\text{AU}$:n`.
- [Minor] sim-390 (canvas labels "jalkapallo / ihminen / sinivalas" and their sizes) — at 390 px the label text on the canvas is about 9 px, much smaller than the 17 px body text; the 1280 capture is fine. Readable but cramped. Fix: scale canvas label size with the canvas width in the shared sim-embed.
- [Minor] fig-8 (interactions, heikko panel, `\bar{\nu}`) — the antineutrino label and its arrow are pale grey and small at 390 px (low contrast); the electron `e^-` is clear. Fix: use muted ink `#6b7480` or ink for the label.
- [Minor] fig-3 (ladder) — the bars rise in equal steps, which can read as additive growth. The figure says "ei mittakaavassa" and shows `·10` between the bars, so this is a note only.

## Checked
contact-1; fig-2, 3, 4, 5, 6, 7, 8 (390); top and hero (contact); sim-390, sim-1280; example-390-1; theory-1280-1 (figure beside text, quiz box, formula).
Not opened one by one: stages Ennusta/Tutki/Teoria/Esimerkit, exit ticket, experiments, theory-1280-2…5 (contact sheets and deterministic checks only).

## Notes
Figures: the labels are LaTeX in one typeface; the axes carry quantity and unit (`d (m)`). The schematic figures are marked "ei mittakaavassa" and `atom-stadium` says the pea is drawn too big. The `\overline{F}` in fig-8 is set correctly. In the example, the formula is set symbolically first and the substitution chain is aligned at `=`. Decimal comma and `\cdot` are consistent. Finnish is fluent and uses the glossary terms consistently (kymmenpotenssi, suuruusluokka, valovuosi, galaksi, havaittava maailmankaikkeus), with no mechanical phrasing.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
