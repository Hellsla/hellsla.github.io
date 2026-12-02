VERDICT: FAIL
CONTENT-HASH: 99e564128dd3d80c

## Blocking
- [Major] inquiry.json `siirto` ("unit": "kertaa"), exercises.json fy6-9-L3-01 ("unit": "kertaa") — the answer field of the English page shows the Finnish word "kertaa" (capture stage-sovella-390-3: `[?] kertaa [Check]`) — an English student sees an untranslated unit next to the answer box — use an English unit ("charges" / "times"); check that the answer check does not depend on the unit string.

## Polish
- [Minor] lesson.md Kaava, `kaavat` line "work done by an electric field :: W = UQ" — the MAFY name heads the battery-energy formula, which the text calls "the energy stored in a battery"; the label reads as a different quantity — keep the MAFY name but let the sentence before it say the formula is the work of the field on the charge.
- [Minor] lesson.md, "Stop and think": "smaller than the emf $E$ of the battery" — the rest of the chapter says "source voltage" (glossary lähdejännite) — write "source voltage $E$".
- [Minor] inquiry.json `virhe` and `tarkistus-2`: display maths ($$ … $$) inside a choice and a hint wraps as "I = (14.0 V − 12.4 V) / : 0.40 Ω / = 4.0 A." with the row starting in a colon and a stray full stop after it (captures sovella-390-3) — write the quotient as one row, or as a fraction, and put the stop inside or drop it.
- [Minor] Worked example, "Formula solved" and exercise L3 solution formula blocks (example-390-1, open-exercises-L3-1280-4): rows of different widths sit ragged (first row left, others pushed right) — set the equations in one left-aligned column.
- [Minor] sim canvas (sim-1280): tick label "2.0" touches the red circle at the start and the unfilled battery shows "+" only at the far right; at 1280 px the "Energy in charging" heading sits far above its text (theory-1280-3) — spacing only.

## Checked
- Opened fig-1 … fig-6 at 390, intro-1280, top/sim-390 and sim-1280, example-390-1 and -2, theory-1280-2 and -3, stage-sovella-390-1/2/3, stage-tutki-390-1, open-tarkista-1280-1, open-exercises-1280-3 and L3-1280-4. Contact sheets, the other exercise captures and the experiment captures were not opened one by one; layout and accessibility checks were not repeated. The hash was the same at the start and the end.
- Figures: the hero is restrained and legible; the circuits (fig-2, fig-4) have consistent current arrows (purple) and a correct battery polarity; fig-3 has units on both axes and a labelled area; fig-5 is crowded at 390 px, but its labels do not collide; fig-6 arrows add up (7.6 + 1.1 + 0.3 = 9.0 Wh).
- Typography: units and symbols are in KaTeX, decimal points are right for English, and `\cdot` and the colon are used. No red source found in the captures I opened.

## Scores
illustrations 4 · typography 4 · language 4 · accessibility 4
