VERDICT: PASS
CONTENT-HASH: e37e5b90dd1278d1

## Blocking

## Polish
- lesson.md:118 — the definition "Kitkavoima on pintojen välinen voima, joka vastustaa liikettä" conflicts slightly with check-1 (a box moving with the belt has no friction) and with the guardrail (friction opposes sliding relative to the surface) — write "joka vastustaa pintojen välistä liukumista", the wording check-1's feedback already uses. Minor.
- lesson.md:360 — "Moottorin voima 48 kN on tarkka arvo … eikä sitä tarvitse pyöristää" gives a wrong reason for the rounding. 96 kN already has the two significant figures of 48 kN — give that as the reason. Minor.
- lesson.md:166 (figure "systeemit") — the arrow for the combined weight $\overline{G}_A+\overline{G}_B$ is as long as $\overline{G}_A$ alone in the left diagram (108 px each). Each diagram is right on its own, and the figure does not claim to be to scale. A longer right-hand pair would avoid the wrong impression. Minor.
- inquiry.json exp-1 mistake 5.625 — the value is a linear extrapolation in force (slope −0,225 m/N). The feedback "yhtä suurin askelin" fits it only loosely. Could say "oletit liukumatkan kasvavan tasaisesti kitkan pienentyessä". Minor.

## Checked
- One recompute script (all values matched): lesson-answers.py, 96 kN, G = 98,1 N, push a = 9,0 m/s² and F = 130/110/100/90 N, sliding s = 1,125/2,25/4,5 m and t = 0,75/1,5/3,0 s, frictionless 12 m in 4,0 s, exp-1 9,0 m (= ½mv₀²/F_μ), siirto 680 N, and the 160, 420, 0 and 5.625 mistakes.
- Collision data (figures.py): readings mirror within ±0,14 N, peak about 4 N at 0,10 s, about 1,4 N at 0,07 s, contact 0,05–0,15 s. These match pred-2, tormays and their feedback.
- sim.js: implements the lesson's model (constant push to v₀, then only G, N and constant F_μ; no friction at rest). It is exact per phase. simState gives s, tl and vl after the run ends. The exp-1 setup (v₀ = 3 locked, surface varied, min 4) isolates the varied parameter. The model box states the limits.
- First law (with the vector ΣF and rest as v = 0) and third law ($\overline{F}_{AB}=-\overline{F}_{BA}$, same kind, different bodies) agree across theory, summary, glossary, options, feedback and the exit ticket.
- The "systems" section handles internal and external forces correctly.
- Third-law pairs never appear on one diagram. Weight/normal force is correctly identified as not a pair (lesson, check-2, check-3 model).
- Force diagrams checked: curling (no forward force, friction from the rear corner), skaters (equal F_AB and F_BA on separate diagrams), car (F at the tyres equals F_v; F_v ends at the front face), airliner (F_v = F₁ + F₂ at 77 px, lift = G), lamp (G and T only, equal). Velocity is drawn in blue off the body.
- Every choice item has exactly one correct option, and each distractor's feedback is right (kertaus, pred-1, pred-2, tormays, virhe, check-1, check-2).
- The worked example and the siirto solution are symbolic first, have all seven stages, and do a real reasonableness check.
- Scope: only the first and third laws, with the second law deferred to its own chapter. Within FY4's central contents.

## Scores
- Dimension 1 (physics and mathematical correctness): 5. Every number, law and diagram checks out. There are only wording-level minor issues.
- Dimension 6 (models and data, physics): 5. The sim's model values and the example sensor data are labelled as such. The empirical rule F_μ·s = const is stated as an assumption when it is extrapolated.
- Findings: four Minor (polish). No Critical or Major findings, and no A or B findings.
