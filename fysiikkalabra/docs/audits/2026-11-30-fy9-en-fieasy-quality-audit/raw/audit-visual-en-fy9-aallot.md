VERDICT: PASS
CONTENT-HASH: 8fe89f76d0aefc29

AUDIT (report only), English version, judged on current main. Counts: Blocking 0, Minor 6 (1 inherited).

## Blocking
(none)

## Polish
- [Minor] exercise list, `fy9-aallot-stage-exercises-1280` — "4.1-1 A guitar string and tuning 15 p", "20 p": "p" is the Finnish abbreviation for points; an English reader does not know it (same for `fy9-koe` "16 p"). Proposed fix: shared interface string "pts" (lang/en.json), not per unit.
- [Minor] unit.md Sound formulas, `selita-390-4`: subscripts \text{L}$, \text{H}$, \text{H}$ are Finnish (lähde, havaitsija, huojunta) and the text says only "the speed of the source", "beat frequency"; an English reader cannot link L/H to words. Fix: keep MAFY symbols (project convention) but add the word once in the "where" sentence ("\text{L}$ (L = lähde, source)"); decide with the teacher.
- [Minor] figure `ominais` (`selita-390-4`, `selita-1280`): string has no N/A labels while the pipes do; legend text about 9 px at 390 (inherited from fi audit: same figure issue). Also `pilli` ("pressure wave" drawn as transverse sine, no pressure axis; labels about 9 px at 390, `selita-390-2`) (inherited from fi audit).
- [Minor] Sovella "Car suspension" reasonableness block, `sovella-390-1x` (contact #21): ": the body bobs up and down…" starts a line with a colon after the chain; same in "Train passes the platform" ("≈ 34.1 s;") (inherited from fi audit: orphan punctuation). Fix: reflow, put the punctuation after the chain on the same row.
- [Minor] Sovella "Read the graph", `sovella-1280-1`: option "The wavelength is /bin/bash.40\,\text{m}$, because the distance between the peaks is /bin/bash.40$." — last "0.40" has no unit. Fix: add "/bin/bash.40\,\text{s}$"? (check the intended mistake: the peak distance on a t-axis is in seconds, so the unit is meaningful to the distractor); at least give it its unit.
- [Minor] Substitution " = 90\,\text{kg}\cdot9.81\,\text{m/s}^2 / 0.0080\,\text{m} = 110363\,\text{N/m}$" (contact #20/#21): five-digit unseparated number; use a thin-space group (10\,363$) or 3 s.f.

## Checked
Contact sheets 1–5; top/intro-1280; selita-1280-1, -2; selita-390-2, -3, -4, -5; sovella-1280-1; exercises-1280; tutki-1280-1; tarkista-1280-1. Figures opened: hero, kartta, pilli, ominais (captures). Graph `fy9-aallot-s3-T`/`s3-lin` live only in solutions.md and no capture shows them: NOT judged (visual verification of those two graphs incomplete; the fi audit's finding on s3-T stands, not re-verified for en). Sovella 390/1280 parts 2–12 and teacher captures seen only on contact sheets. Decimal point, KaTeX units, aligned chains, no overflow seen. English prose reads fluently and the terms are consistent.

## Scores
illustrations 4 · typography 4 · Finnish(English) 4 · accessibility 4
