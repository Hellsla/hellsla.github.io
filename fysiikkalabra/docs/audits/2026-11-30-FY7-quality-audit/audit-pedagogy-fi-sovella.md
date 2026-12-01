VERDICT: PASS
CONTENT-HASH: ecc3b4f9a728f045

## Blocking
(none)

## Polish
1. Minor: tasks.json fy7-s5 a) — "Muodosta mittauksista kuvaaja, jonka kaikkiin kuuteen pisteeseen sopii mallin mukaan sama origon kautta kulkeva suora." The prompt tells the student that one straight line through the origin must fit every point, which leaves only the choice of axes (kλ against sinθ). Fix: "Muodosta mittauksista kuvaaja, josta voit määrittää hilan viivatiheyden. Perustele akselien valinta."
2. Minor: tasks.json fy7-s4 c) and e) — "heijastuu kokonaan ytimen ja kuoren rajapinnasta… rajakulma" and "Suojaikkunan kalvo… heijastaa mahdollisimman vähän" name total internal reflection and the thin film in the prompt itself. Fix: describe the requirement ("valo ei saa vuotaa kuoreen"; "ikkunan heijastus on mahdollisimman heikko") and make the student pick the model.
3. Minor: solutions.md fy7-s4 a) — "kolme merkitsevää numeroa, koska huippu on ruudukon viivalla" but part d) states the reading uncertainty as ±0,05 µm, that is ±36 K. Fix: state a) as "noin $1{,}2 \cdot 10^{3}\,{}^\circ\text{C}$" and refer to d) for the uncertainty.
4. Minor: coverage and the set's breadth — docs/coverage/FY7.md leaves "kuvaajan laatiminen aineistosta" as a thin gap ("2 p"), yet fy7-s5 a) alone carries 5 points of graph building. The gap is real only in the sense that one task covers it; polarisation, the magnetic dipole and ferromagnetism are in no task. Fix: let one part of s2 or s4 ask for a short graph or a qualitative polarisation argument, or accept it as a consciously narrow set.
5. Minor: the b), c) and d) parts of fy7-s1 depend on each other (v → U_s → B, dx), so a b) error is carried forward. Fix: add "Hyväksytään myös: seuraukseen virheestä b)" to the solution.

## Checked
- Every task is an unfamiliar but authentic situation (ion implanter, hub dynamo, mine power line, rolling-mill pyrometer, hydrogen lamp) with a figure or table the student must read or use; the headings do not name a model.
- Five parts of rising demand each, ending in a word part that evaluates a claim (the engineer, the cyclist, the councillor, the foreman, the student). The claims are physically interesting.
- I recalculated answers: 725 km/s, 2.90 kV, 0.207 T, 7.24 cm, 33.3 Hz, 18.8 km/h, 11.4 km/h, 0.95 N, 846 kW, 28 kW, 17.2 kV, 8.5 N/m, 1176 °C, 80.4°, 13.8°, 362 nm, 600 1/mm, 589 nm. All agree.
- The rubrics are specific, and the points go to relevant things; the shared keys are used with `detail`.
- The solutions are complete, with the principle explained, symbolic first, and a reasonableness check. In s4 and s5 the "Hyväksytään myös" and "Yleisiä virheitä" sections are real mistakes.
- s5 d) and s4 d) really test uncertainty, and an incorrect assumption (the black body) is argued with the model's own limits.
- The competencies are spread out and no task repeats another's kind. Calculation dominates, with one graph task.
- Workload: 25 parts and 85 points, about 2.5–3 hours; acceptable for a module-end set if the intro lets the student choose.
- `coverage.py --check` is OK.

## Scores
- 2 Learning path and activities: 5 — an authentic, connected sequence with claims to evaluate.
- 3 Form: 4 — a long set, with parts that depend on each other.
- 4 Tasks and solutions: 5 — verified numbers, real common mistakes, specific rubrics.
- 5 Finnish: 4 — fluent; precise terms.
- 6 Phone use: not examined (no captures in the packet).

Findings: Critical 0, Major 0, Minor 5.
