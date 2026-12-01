VERDICT: PASS
CONTENT-HASH: 8dbc2bc73505112c

## Blocking


## Polish
- content/fi/FY7/fy7-8/lesson.md:157 — the lesson no longer gives $P = \sqrt{3}\,UI\cos\varphi$ or the term pääjännite, but the exercise set still needs them: the exercise "Kantaverkon kolmivaiheisen 400 kV:n johdon …" asks for the power without giving the formula (solutions.md:42–49 use it and "pääjännite"), and the aineistotehtävä gives it in its text. Not an error in the lesson; for the exercise review (separate hash): either give the formula in that task text or restore one line in the theory.

## Checked
- Caption of the 750 kV photo: $P_\text{h} = RI^2$ now matches the symbol of the Kaava section (line 85) and the summary (line 214); physics unchanged (same power at higher voltage → smaller current → smaller loss).
- Three-phase paragraph (line 157): "400 kV on vaihejohtimien välinen jännite" is right (line-to-line voltage); "suuri siirtojännite pienentää virtaa ja häviöitä" holds for the same transmitted power, which the surrounding theory states; the two-conductor model $P = UI$ is still declared as the calculation model.
- Summary line 216 agrees with line 157; no leftover √3, cos φ, tehokerroin or pääjännite anywhere in lesson.md, inquiry.json or exit ticket (grep).
- inquiry.json sim model box (line 108) "kolmivaiheinen, mutta häviön riippuvuus virrasta on sama" stays consistent with the shortened theory.
- inquiry.json pending text: wording only, refers to the existing Ydinajatus section under Teoria.
- Figures: changes only teacher-approved pictures; grid figure's alt text still says three-phase lines are drawn single-line, consistent with the text.
- Hash 8dbc2bc73505112c at start and end.
