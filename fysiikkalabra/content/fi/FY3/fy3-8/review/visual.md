VERDICT: FAIL
CONTENT-HASH: 82008afbd59c8a22

## Blocking
- [Major] content/fi/FY3/fy3-8/inquiry.json, Ennuste 3 Bea feedback (line 123) — it still says "Simulaatio ei näytä tätä epäsymmetriaa, sillä se piirtää värähtelyn symmetrisenä", but the sim now draws an asymmetric potential energy graph with a growing mean distance — the text contradicts the figure and may make the student skip it — write e.g. "Mikromalli piirtää värähtelyn symmetrisenä, mutta sen alla oleva potentiaalienergian kuvaaja näyttää epäsymmetrian."
- [Major] sim.js bond graph, label "keskietäisyys" (fy3-8-exp-exp-2-390-1, T = 70 °C) — the potential curve runs through the end of the word ("yys"); the key label of the new graph is struck through on a phone — raise the label and its dashed line (e.g. baseline about `yb - 50`) and check at −40, 70 and 120 °C.
- [Major] inquiry.json, `model` text (Mallin oletukset) — "Kuvaaja on epäsymmetrinen … Kuvaaja on laadullinen" never says which graph; the sim has two, and `howto` uses "Kuvaajan" for the (T, Δl) graph — the new explanation's subject is unidentified — write "Potentiaalienergian kuvaaja on epäsymmetrinen, joten kun hiukkaset värähtelevät voimakkaammin, niiden keskimääräinen etäisyys kasvaa. Se on laadullinen."

## Polish
- [Minor] sim canvas, phone — "välit +0,0600 %" nearly touches the title "potentiaalienergia Ep" below it — move the bond graph a little lower.
- [Minor] sim canvas — the label "keskietäisyys" differs from the chapter's "keskimääräinen etäisyys" — use one form, or introduce the short form in the `model` text.
- [Minor] sim canvas, 1280 px — the empty band between the chart and the bond graph is larger than needed — tighten it.

## Checked
- Opened: fy3-8-sim-390, sim-1280, sim-t50-1280, lab-1280, exp-exp-1-390-1, exp-exp-2-390-1 (also enlarged), open-ennusta-1280-1.
- Delta: bond graph, canvas height, howto and model texts (from source; their disclosures are closed in the captures). Layout around the sim survived, no horizontal clipping.

## Scores
illustrations 4 · typography 5 · Finnish 3 · accessibility 4
