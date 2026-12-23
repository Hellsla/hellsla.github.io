VERDICT: PASS
CONTENT-HASH: a8a7f838eec89f78

## Blocking
None.

## Polish
- inquiry.json:175 (simulaatio, howto) — in koe-1 at 30 mm and koe-2 at R₁ = 10 mm no line passes through the receiver although e₀ is 0.445 V and 0.285 V. NYT: "so the number of lines passing through the receiver tells the size of the flux." -> UUSI: "so the number of lines passing through the receiver tells roughly the size of the flux. If no line passes through, the flux is small but not zero."
- inquiry.json:63 (ennuste-etaisyys, "About half") — the same feedback says half is lost by 9 mm, under half the coil radius. NYT: "The field weakens steeply once the distance becomes as large as the radius of the coil." -> UUSI: "The flux through the receiver falls steeply even at distances smaller than the radius of the coil."
- inquiry.json:153, 157, 166 (ennuste-kuitu, wrong options) — 0.18 dB/km is a maximum, as the theory and the correct option now say. NYT: "about $1.6\,\%$ of the power" -> UUSI: "at least about $1.6\,\%$ of the power".
- lesson.md, figure charger, aria-label — the green triangle is drawn only in the right panel. NYT: "the green triangle at the centre of the coil shows" -> UUSI: "the green triangle in the right-hand panel shows".

## Checked
- Read in full: lesson.md, inquiry.json (every option, feedback, hint, mistake, solution, model answer, criterion), lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js. No earlier report was used.
- Computed with own code: flux and e₀ by a Neumann integral (independent of the elliptic formula) at z = 3–40 mm and R₁ = 10–40 mm; shares; best radius near 35 mm. All agree.
- Computed with own code: worked example, both pysahdy numbers, half-distance, 100 km share, graph end points, delay per km, mittaus-lataus and its mistakes, siirto and its mistakes, tarkistus-2 and its mistakes, exit ticket. All agree.
- Simulation run in the browser at 11 settings: Φ₀, e₀, share and line counts match; both experiments isolate their varied parameter.
- Figures from the built page: charger field direction and line counts, hob eddy current opposite to the coil current, attenuation graph; hob photo.
- Causes: induction, eddy currents, ferromagnetic base, aluminium, ferrite, fibre losses.
- Exactly one correct option in each choice task.
- Not judged: exercises/. Not verified against sources: Ravenscraft and Corning values.
