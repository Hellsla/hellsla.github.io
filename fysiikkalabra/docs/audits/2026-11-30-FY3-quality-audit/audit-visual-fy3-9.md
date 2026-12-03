VERDICT: PASS
CONTENT-HASH: b30d96418838c078
Mode: audit (full)

## Blocking
(none)

## Polish
- [Minor] fig-2 micro-boyle (fy3-9-fig-2-390) — the label "osuma" floats between the cylinders and points at no marker; the dark "+" wall hits are not explained — fix: put "osuma" next to one marker with a short leader line, or drop the word and say the marks in aria-label only.
- [Minor] fig-4 boyle-graphs (fy3-9-fig-4-390, theory-1280-2) — the lower graph's title "p (kPa)" sits tight under the upper graph's tick numbers (about 10 px); the curve is drawn solid beyond the first and last point (V < 10 ml and V > 40 ml) and the points are not marked as example data — fix: more space between the panels, dash the part beyond the data, and say "esimerkkimittaukset" in the description.
- [Minor] lesson.md Kaava — plain "(Pa)", "(m³)", "(K)" in the symbol list, and "lisäämällä 273,15:" without the unit; the experiment paragraph ("Boylen laki voidaan todentaa kokeellisesti…") is about 150 words and holds the method, the 1/V idea and the simulation instruction — fix: "($\text{Pa}$)", "$273{,}15\,\text{K}$"; split after "…vaikea nähdä, onko kyse juuri kääntäen verrannollisuudesta."
- [Minor] sim-390 — the buttons "Tallenna mittaus" / "Tyhjennä" touch the canvas card with no gap; canvas axis numbers are small at 390 px; the instruction text uses straight quotes (Paina "Tallenna mittaus") — fix in the shared sim component spacing; use ”…” quotes.
- [Minor] fig-3 iso-processes (fy3-9-fig-3-390) — in the isochoric panel the heat arrow label $Q$ touches the left cylinder's wall; the isobaric panel's dashed level line ends at the right piston without a label — fix: nudge $Q$ 6 px right, label the line "sama paine/ mäntä nousee" only if the description needs it. Note: the packet's deterministic "answer positions" is FAIL (not a visual matter).

## Checked
fig-1…fig-5-390 (hero, micro-boyle, iso-processes, boyle-graphs, absolute-zero), sim-390, theory-1280-2. Figures are legible, correct in axes, units and ticks; the absolute-zero extension is dashed and named as an extension, the hot/cold colours follow the palette, nothing is clipped. Not opened: example, intro, lab, tarkista, exercises and their opened states (relied on the deterministic layout checks).

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
