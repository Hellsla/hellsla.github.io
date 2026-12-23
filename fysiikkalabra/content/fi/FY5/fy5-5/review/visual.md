VERDICT: FAIL
CONTENT-HASH: a50a4e297c880c85

## Blocking
- [Major] assets/sims/fy5/fy5-5/sim.js (sim-390, exp-koe-1-390-1) — the new minimum arrow length (`8*U`) breaks proportionality in ordinary states. At the default 10 t, 2 t, 4 m the readout shows a2 = 5·a1, but on a phone the orange arrows are about 2.5 : 1 (a1 should be 6.5 canvas units, is drawn 12.8). From r = 6 m they look nearly or exactly equal; force arrows also stop shrinking at large r. — Students are told to compare the arrows, so the picture contradicts the readout and the lesson's point (same force, different accelerations). — Draw lengths true to scale (floor only where the arrow would vanish, about 2–3 units, with a small head), or choose a scale or a default at which no arrow in the experiment states reaches the floor.

## Polish
- [Minor] sim-1280, lab-1280 — the fullscreen button covers part of "N" in the scale label "100 µN" — lower the wide-layout scale bars (yS1, yS2) or move them left.
- [Minor] sim at r = 2 m — force arrows reach past the other boulder's centre, so F1's head lies on m2 — a somewhat smaller FMAX (about 75) would keep the heads apart from the partner's centre.
- [Minor] inquiry.json howto — "piirretään lyhimpänä nuolena" is unclear; if a floor remains: "Hyvin pieni voima tai kiihtyvyys piirretään lyhyenä nuolena, jotta sen suunta näkyy. Sen pituus ei silloin ole mittakaavassa."

## Checked
- sim-390, sim-1280, lab-1280, stage-tutki-390-1, exp-koe-1-390-1, exp-koe-2-390-1
- fig-7-390, theory-1280-3, the rakenteet webp: arrows now reach the clumps, no defect
- own renders of the sim at 390 and 1280 px (10/10 t 2 m, 1/1 t 10 m, 10/1 t 2 m) and the opened Käyttöohje
- solution wording change judged from the diff

## Scores
illustrations 3 · typography 5 · Finnish 4 · accessibility 4
