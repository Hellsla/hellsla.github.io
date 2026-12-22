VERDICT: PASS
CONTENT-HASH: 06bc7718f55fa0c1

## Blocking
(none)

## Polish
- inquiry.json koe-2 (johtopaatos prompt, `model`) — the simulation only computes eta*P_o, so koe-2 confirms the program's arithmetic more than the physics; intro already says so, but a sentence tying the constancy of the ratio to the student's own table (not just "mallin arvo") would help — add one line to the question: "Mitä tapahtuisi suhteelle, jos ajan tilalle vaihtaisi tehon?".
- inquiry.json ennuste-1 and koe-1 are `optional` and koe-1 sits in "Lisää tutkittavaa": a student who skips them never meets the petrol-engine case that the table and the summary mention. Acceptable on the core path; consider one line in the table text pointing to it.
- lesson.md "Yleinen virhekäsitys" and Kaava section — fi-easy reads close to the standard text (e.g. "verrannollinen", "Sankey-kuvio", "suhdeluku"). Explain "verrannollinen" (= kaksi kertaa leveämpi nuoli, kaksi kertaa enemmän energiaa) at its first use.
- lesson.md "Energian säilyminen ja häviöt" — paragraph with two formulas and a third derived form (E_a = η E_o, E_o = E_a/η) is dense; give the two rearrangements as a short list.
- inquiry.json tarkistus-3 is optional and is the only check that asks the student to explain; keep it on the core path if the lesson is shortened elsewhere.

## Checked
- Hash at start and end identical (06bc7718f55fa0c1, fi-easy); the exercise set was not judged.
- Path: prerequisite fy2-3 (P = ΔE/Δt) is retrieved through the lamp situation (kertaus), then the lesson reaches η = E_a/E_o = P_a/P_o and nothing from FY3 (no chain efficiencies, no Q = cmΔT).
- Hook question (where does the lamp's energy go, how to measure goodness) is answered only after prediction, experiment and the reflect item; no answer disclosed up front.
- Ennuste 2 distractors are misconception-based (purpose = efficiency, "almost LED"); each feedback repairs the idea and names the model value; option figures (Sankey arrows) are legible at 390 px and show only the percent the option claims.
- Koe-2 locks device and P_o and varies t; the choice question can be refuted by the table (ratio constant, not growing or shrinking), so the experiment can contradict a wrong prediction.
- Simplifications stated at use (constant eta, steady power, values typical not measured); load-dependence of petrol engine named.
- Worked example has seven stages, one step each, symbolic before numeric, with unit conversion and sanity check.
- Etsi virhe and the siirto task have concept-level mistake feedback and three hints; the 330 % error ties back to conservation.
- Exit ticket (η from E, P_a/P_h, "high power means high efficiency" claim) tests the core idea and the common misconception.
- Phone: 390 px captures show no clipping; sim and experiment sit side by side at 1280 px with controls and readout visible.
