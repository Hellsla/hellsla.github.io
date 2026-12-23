VERDICT: PASS
CONTENT-HASH: 81208fb24c6d05ff

## Blocking
None.

## Polish
- inquiry.json:328 (virhe, correct option's feedback) — with the factor 1.41 the product is 6.44, not 6.46. NYT: "$4.57\,\text{cm} \cdot 1.41 = 6.46\,\text{cm}$" -> UUSI: "$4.57\,\text{cm} \cdot \sqrt{2} = 6.46\,\text{cm}$".
- lesson.md:56 — read literally, this drops the field from the electric force (F = |q|E). NYT: "The magnitude of the force depends only on the magnitude of the charge $|q|$, not on its sign." -> UUSI: "The magnitude of the force, $|q|E$, does not depend on the sign of the charge."

## Checked
- Read in full: lesson.md, inquiry.json (every option, feedback, hint, mistake, solution, model answer, criterion), lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, meta.json. No earlier report was used.
- Computed with own code, lesson: proton F, r and weight; both r-graph lines; worked example v, m, u, Ne-22 distance; m_p/m_e; LHC energy per proton; exit ticket. All agree.
- Computed with own code, inquiry: kertaus (all four options), ennuste-2, koe-1, koe-2, virhe (both versions), siirto and its two mistakes, tarkistus-3 and its mistake. All agree.
- Own RK4 path: d = 10.44 and 20.89 cm, speed unchanged; selector deflection 0 for all four particles.
- Simulation run in the browser at 12 settings: d, y, end speed, forces and curve directions are right, including H⁻, field into the page, and E ≠ v·B. Both experiments isolate their varied parameter.
- Force and path directions (v × B, sign of q) in force-dir, circle-path, spectrometer, cyclotron, track-sign, the four radius options and the hero, from the built page; the three photos against their captions.
- Exactly one correct option in each choice task; feedback physics right.
- Conditions stated: perpendicular uniform field, v much less than c, gravity neglected. Within FY7 scope.
- Not judged: exercises/. Not verified against sources: LHC data, photo details.
