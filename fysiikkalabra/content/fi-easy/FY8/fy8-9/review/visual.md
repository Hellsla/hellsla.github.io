VERDICT: PASS
CONTENT-HASH: b40e06676a7685e1
SCOPE: delta simulation,tests-weakened,wording from 10e59ab40e812232 base b364530

## Blocking
(none)

## Polish
- [Minor] sim.js / captures — The removed note ("Oranssi kiekko: ydin, joka ei ole hajonnut. Harmaa rengas…") leaves no on-canvas explanation of the grey ring or the dashed law line. The Käyttöohje still explains both, which fits the "little text in the simulation" rule. The captures show only t = 0, so I did not see the grey rings or the "Tauko" button.
- [Minor] inquiry.json howto — "*Tauko* pysäyttää sen" matches the new button label. The lang file's "Pysäytä animaatio" is a different control, so there is no conflict.

## Checked
- Delta: sim.js (note paragraph removed, button label "Pysäytä" -> "Tauko"), the inquiry.json howto wording, and the changed tests/sims/fy8-9.json (not judged visually).
- Opened fy8-9-sim-390.png, fy8-9-sim-1280.png and fy8-9-stage-tutki-390-1.png.
- Layout held at 390 and 1280 px: nothing clipped, readout set in LaTeX, controls and closed boxes (Käyttöohje, Mallin oletukset, Laskennan selitys) intact.
- Other captures were not opened because the diff does not touch them.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 5
