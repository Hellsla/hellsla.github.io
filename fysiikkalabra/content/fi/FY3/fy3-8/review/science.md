VERDICT: FAIL
CONTENT-HASH: 82008afbd59c8a22

## Blocking
- inquiry.json:123 (`pred-3`, feedback of the correct option) — **A, internal contradiction.** It says "Simulaatio ei näytä tätä epäsymmetriaa, sillä se piirtää värähtelyn symmetrisenä; Teoriatiivistelmä perustelee sen." The simulation now has the potential energy curve, which shows exactly this asymmetry (at 20 °C the turning points are −0,44 and +0,79 from the minimum, and the mean distance lies on the far side), and the `model` box says "Kuvaaja on epäsymmetrinen". Fix: "Simulaation hiukkashila piirtää värähtelyn symmetrisenä, mutta potentiaalienergian kuvaajassa epäsymmetria näkyy: hiukkanen heilahtaa kauemmas kuin lähemmäs, ja keskietäisyys kasvaa lämpötilan noustessa."

## Polish
- inquiry.json:141 (`model`) — "Kuvaaja on epäsymmetrinen … Kuvaaja on laadullinen" does not say which graph; "kuvaaja" elsewhere means the (T, Δl) graph, which is quantitative. Write "Potentiaalienergian kuvaaja".
- inquiry.json:141 (`model`) — the bond curve is the same for every material: aluminium and borosilicate glass show the same shift of the mean distance, though their α differ sevenfold. Add "ja sama kaikille aineille".
- inquiry.json:140 (`howto`) — "Katkoviiva on 20 °C:n tilanne" is true of the lattice and the rod, but the red dashed line of the bond graph is the present mean distance. Limit the sentence to the lattice and the rod.
- sim.js `well()` — the grey dashed line for the bottom of the well runs from y0 to Y(−1), the same point, so it is never visible. Draw it upwards, or remove it; a visible reference would make the shift of the mean readable.

## Checked
- Recomputed in one script, all agree: worked example 86,4 mm; pred-1 and pred-2 6,00 and 12,0 mm, 0,0600 %; `olomuodot` 0,36, 2,1, 11, 34 cm³; `virhe` 27,9 and 1,84 mm; `siirto` 44 mm (43 mm with glass); check-2 23; exit ticket 21 mm; all listed mistake values.
- Ran the sim at eight settings: dT, dL, L and rel equal αl₀ΔT; both experiments give the values the feedback quotes.
- Bond curve: the sim's time-averaged distance equals the analytic Morse mean at −40, 20, 70 and 120 °C (0,207; 0,271; 0,330; 0,394) and rises with T.
- exp-1 and exp-2 each isolate the varied parameter.
- Conditions of the formulas, γ ≈ 3α and the water anomaly are right and stated where used.
- Every choice item has exactly one correct option; the other feedbacks are right.
- Figures: particles, flask, rod and hole options show the intended physics.
