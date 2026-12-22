VERDICT: PASS
CONTENT-HASH: 9d5769fca08bd111

## Blocking

## Polish
- assets/sims/fy4/fy4-10/sim.js:1150 — in the räjähdys case the slider labels still read "Alkunopeus $v_1 = 0{,}6\,\text{m/s}$" (exp-3 capture) while the model starts both gliders at rest (model.js `create`); the slider is disabled but does not look it at 390 px, so a student could think glider 1 moves. The Käyttöohje and the readout ($p_\text{kok} = 0{,}000$) explain it — show $0$ or hide the value in the label while `rajahdys` is selected.
- assets/sims/fy4/fy4-10/sim.js:1225 — the canvas names the bumper forces $\overline{F}_1$, $\overline{F}_2$, while the theory and the figure *vuorovaikutus* use $\overline{F}$ and $-\overline{F}$; not wrong (the lengths are equal), but the same names would tie the sim to the derivation.
- content/fi-easy/FY4/fy4-10/exit-ticket.json:2 — the air rifle "on levossa": if the shooter holds it, the shoulder's push is external; the model answer's "impulssi … merkityksettömän pieni" covers it (C), but "vapaasti riippuva" or "ampujan voima jätetään huomiotta" would make the condition explicit.

## Checked
- One Python + Node run: model.js itself (RK4, 0,2 ms) for tarra/kimmoisa/rajahdys/kimmoton × $m_2 = 0{,}20/0{,}40/0{,}60\,\text{kg}$ against my analytic values and lesson-answers.py: all agree (e.g. kimmoisa $0{,}20/0{,}80$, $0{,}00/0{,}60$, $-0{,}12/0{,}48$; tarra $0{,}40/0{,}30/0{,}24$, $E_\text{k}' = 0{,}048$–$0{,}0288\,\text{J}$; räjähdys $\mp0{,}632$/$1{,}265\,\text{m/s}$, $p = 0{,}253$). Momentum drift ≤ $10^{-15}$, energy-sum drift ≤ $10^{-6}\,\text{J}$.
- Sim physics: equal and opposite bumper forces, momentum emerges, $E_\text{k}+E_\text{p}+E_\text{sis}$ bookkeeping consistent (spring relaxing without contact goes to $E_\text{sis}$); critical damping makes the velcro stick at maximum compression; limits stated in `model`/`calc`.
- Experiments 1–3: initial state, locked keys and varied $m_2$ isolate the parameter; simState gives u1, u2, pJ, EkJ at those values.
- Predictions 1–3 and every experiment question: exactly one correct option, each distractor's feedback right (0,42 = $v/\sqrt2$).
- Retrieval, Etsi virhe (0,025 vs 0,475), siirto (1,0; mistakes 2,4, 0,706 relative-velocity case, 5,76), check-2 (0,15; 0,60, 0,20) recomputed.
- Worked example: symbolic first, 1,14 → 1,1 m/s with two sig. figs, $E_\text{k}$ 38,25 → 32,49 kJ (15 %).
- Theory: derivation from N3 incl. variable force, conservation condition stated everywhere it is used, billiard derivation $2v_1'v_2' = 0$, perfectly inelastic = maximal loss, explosion energy source; no "lämmöksi".
- Figures: *tarra* to scale (½v, equal p), *tyypit* momenta, *vuorovaikutus* labels consistent with text.
- Scope: one-dimensional only, within FY4 central content; glossary terms used as defined.
