VERDICT: PASS
CONTENT-HASH: 8c950558e4f8652d

## Blocking
(none)

## Polish
1. [Minor] inquiry.json ennuste-3 — prediction needs the magnetic force's dependence on q and v, taught only in Teoria after the experiment; the student can only guess ("Se kaartuu, koska kentät on säädetty protonin massan mukaan"); no option covers "raskas/hidas kaartuu magneettisen voiman suuntaan" — fix: give the premise "magneettinen voima on suoraan verrannollinen varaukseen ja vauhtiin" in the prompt, or add that distractor.
2. [Minor] lesson.md aurora-levi caption — "kiertävät kenttäviivojen ympäri ja kulkevat niitä pitkin" describes helical motion the text never teaches (only perpendicular and parallel cases); the cyclotron photo caption shows a ring whose B is fixed while the text says B is raised to keep r constant — fix: one sentence on oblique motion, or caption the aurora without the helix; say the 1939 cyclotron differs from a ring accelerator.
3. [Minor] inquiry.json johtopaatos criteria — "Mainitsin, että luvut ovat mallin arvoja." assesses wording, not what the question asks; the prompt packs three questions — fix: drop the criterion from the list (keep it in the model answer) or split the prompt.
4. [Minor] inquiry.json exit ticket 1 — plain substitution v = E:B; the core idea (a magnetic force does no work) is not asked — fix: replace or add a question on why speed stays constant.
5. [Minor] inquiry.json virhe, option 2 feedback — display `$$\begin{aligned}…$$` mid-sentence followed by ", ja opiskelija…" — fix: inline chain `$2{,}0\,\text{kV} = 2000\,\text{V}$`.

## Checked
- Opening question (C-14 vs C-12) is answered in the spectrometer section and reflect; slot goals covered, nothing extra.
- Predictions 1–2 can be refuted by koe-1 (v at the end, d at two speeds); distractor feedback names the misconception.
- Experiments lock the right parameters; sim (390 and 1280 px) readable, Käyttöohje/Mallin oletukset behind boxes, forces shown at launch.
- Numbers recomputed: 10,4/20,9 cm, 3,32·10⁻²⁶ kg, 20,0 u, 27,4 cm, 0,225 T, 6,2 cm, 0,159 T/12,4 cm mistake values: all correct.
- Worked example has seven stages, one step each, solved symbolically before substitution.
- Finnish: terms and case endings ($24{,}9\,\text{cm}$:n) correct.

## Scores
- 2 Learning design: 4 — predict, measure, theory, transfer in order; ennuste-3 weakly grounded.
- 3 Lesson form: 4 — figures follow paragraphs, staged example; aurora/cyclotron captions drift from the text.
- 4 Exercises/checks: 4 — misconception-based distractors, real mistake values; exit ticket 1 is routine.
- 5 Finnish: 5 — no errors found.
- 6 Phone/interaction: 4 — sim and layout clean at 390 px; workload (3 predictions, 2 experiments, 4 checks) is at the upper limit of an hour.

Findings: Critical 0, Major 0, Minor 5.
