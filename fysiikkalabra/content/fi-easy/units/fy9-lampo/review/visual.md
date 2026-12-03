VERDICT: PASS
CONTENT-HASH: 178e772f13a2696a

## Blocking
(none)

## Polish
- [Minor] Tutki graph (stage-tutki-390-1): x-axis tick numbers (40 ... 320) sit very close together at 390 px and the axis title overlaps visually little room; use every second tick label or a larger label gap.
- [Minor] Theory graph (selita-390-3): in-plot labels ("Q = sm = 334 kJ", "Q = cmΔT = 419 kJ") render at about 10 px on a phone; slightly larger type would help. The first point at about -10 degC lies close to the y-axis and is easily missed.
- [Minor] Sovella solutions (sovella-390-6, -9, -10): units written as stacked fractions inside substitutions (J over kg·K, W over K) are tiny on a phone; a slash form J/(kg·K) in the Sijoitus lines would read better. Known/unchanged convention, not blocking.
- [Minor] Yleisiä virheitä: the quotation "Kahvissa on paljon lämpöä." shows straight-looking marks; use Finnish ”…” on both sides.
- [Minor] s2 task text (changed sentence "Varaava takka varastoi energiaa kiveen ja luovuttaa sitä lämpönä huoneeseen pitkään."): correct and consistent with "ei lämpöä kappaleessa" (energy stored, heat only in transfer). The next sentence "Kivimassa luovuttaa lämpöä huoneisiin seuraavan vuorokauden aikana" repeats it slightly; "Häviö on 150 W jokaista kelviniä kohti, joka on sisälämpötilan ja ulkolämpötilan erona" could be "...sisä- ja ulkolämpötilan eroa kohti". Optional.

## Checked
- Hash verified 178e772f13a2696a at start and end. check_layout fy9-lampo --width 360 OK (fi-easy; en known clipped formula).
- Opened: contact-1..3, top-390, intro-1280, stage-selita-390-1..4 and 1280-2,3 (theory, map figure, heating graph, formulas), stage-tutki-390-1 (graph), stage-sovella-390-6 and -9 (open solutions, hints), stage-exercises-390/1280 (collapsed list; s2 judged from tasks.json text, no open-s2 capture at 360 px, so open solutions were judged from the 390 captures and check_layout 360 OK).
- Hero scene fine; formulas clean, decimal comma and units correct; no red KaTeX.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
