VERDICT: FAIL
CONTENT-HASH: a50a4e297c880c85

## Blocking
- assets/sims/fy5/fy5-5/ (force-arrow scale; content/fi/FY5/fy5-5/inquiry.json:115 `howto`): in Koe 1 the red arrows do not grow with the force. Run at m₁ = 10 t, r = 4,0 m: with m₂ = 2, 6 and 10 t, F is 83,4, 250 and 417 µN, but the arrows look the same length; only the small scale label changes (100, 200, 500 µN). Meanwhile the a₁ arrow grows on a fixed scale. The picture says the force stays constant while the acceleration from it grows, against sim-spec's "voima on suoraan verrannollinen kumpaankin massaan". — Keep the force scale fixed while masses change (at least over m₂ = 1…10 t with m₁ = 10 t at the experiment's r), so arrow length follows F; make the arrows long enough to see the difference (now about 16 px at r = 4 m, mostly on the sphere); update the `howto` sentence "Se vaihtuu, kun muutat massaa" to match.

## Polish
- content/fi/FY5/fy5-5/lesson.md:41 area (Cavendish sentence) — "määritti ... Maan keskitiheyttä mittaamalla" is ungrammatical. Use "Henry Cavendish määritti vuonna 1798 Maan keskitiheyden mittaamalla lyijypallojen välistä heikkoa gravitaatiovuorovaikutusta."
- content/fi/FY5/fy5-5/inquiry.json (`siirto`, mistake 6378) — the feedback argues with g, which belongs to the syventävä section. Use "koska $F \propto \tfrac{1}{r^2}$".

## Checked
- Learning path and slot goals: law, weight, field (marked syventävä), cosmic structures; opening question answered.
- Predictions come before evidence; both experiments can refute them; controls locked.
- Theory figures sit beside their paragraphs and are legible at 390 and 1280 px.
- Worked example staged in 7 steps.
- Tarkista, exit ticket and solutions can be followed; distractors are misconception-based.
- Simulation run at extreme values: no clipping or script errors.
