VERDICT: PASS
CONTENT-HASH: d6a68f79487d60f7

## Blocking

## Polish
- inquiry.json:173 — the correct exp-1 option reads "$E_\text{p}$ decreases and $E_\text{k}$ increases". The suggested rows (t = 1, 2, 3 s) give $E_\text{p}$ = 63, 862, 424 J, so from one row to the next $E_\text{p}$ goes up as well as down. Fix: "when $E_\text{p}$ decreases, $E_\text{k}$ increases by the same amount (and the other way round), so the sum stays the same."
- inquiry.json:247 — the exp-2 feedback quotes "about 143 J … about 838 J". These numbers hold only at the suggested t = 16 s. Fix: add "at $t = 16.0\,\text{s}$", or say "by the last row".
- inquiry.json:116 — the model box says "the energy of motion". Friction lowers the mechanical energy $E_\text{p} + E_\text{k}$, which is the term the lesson uses. The box could also say that friction is taken as the same on the whole track (constant force, not $\mu N$). This is a fair FY2 simplification (C), and the box already states it as "the same amount per metre".

## Checked
- I recomputed every number in one script: worked example 840 − 720 = 120 J (14 %, "less than a fifth"), siirto 335 kJ (×3.9), check-2 2380 J → 2.4·10³ J (4.8 % light; 2400 J is inside the tolerance), data 0.29 J (bounce fractions 0.20, 0.21, 0.18), exit ticket 3.8 kJ, $mgh$ = 981 J. All match.
- Simulation numbers: I integrated the motion myself in arc length with friction μmg. Exp-1 gives 63/918, 862/119 and 424/557 J; exp-2 gives mechanical energy 469/143 J and thermal energy 512/838 J. These agree with the model answer to within 1 J.
- sim.js equation of motion (bead on y = Ax²/2 with tangential friction μmg) derived again: correct. The sum $E_\text{p}+E_\text{k}+E_\text{thermal}$ drifts by at most 0.003 J for every h0 and friction setting, so the constant total is a real result of the calculation. The stick condition |sin θ| ≤ μ matches the friction model.
- Experiments: initial values, locked kitka/h0, the varied t, and the simState keys Ep, Ek, Eth, Ekok exist. The adapter's parameters match.
- Conservation figure: the bars are to scale (0.16 px/J; 800 = 300 + 450 + 50 = 700 + 100). The middle skater sits at h = 3/8 of the rim height, which fits 300 J out of 800 J.
- Definitions: thermal energy vs temperature, heat as net transfer, isolated system stated before $E_\text{initial}=E_\text{final}$, friction creates no energy. These follow the guardrails and FY2 wording, and no FY3/FY4 formulas are used.
- Predictions, checks and virhe: exactly one correct option in each. Every distractor's feedback names the real mechanism.
- Hints and mistakes in the numeric tasks (0.31/0.6/0.12, 505/85/420, 2.38/120/2620) are each correct for the error they name.
- Explain model answers and exit ticket agree with the theory and the summary.
- Content hash was d6a68f79487d60f7 at the start and at the end.
