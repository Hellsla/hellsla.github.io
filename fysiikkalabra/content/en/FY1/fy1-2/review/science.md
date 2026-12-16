VERDICT: FAIL
CONTENT-HASH: bc7fbaf57acd2371

## Blocking
- assets/sims/fy1/fy1-2/sim.js:42,47,54 (`tx`, `sci`, `num3`) — **A** (misleading magnitude, internal inconsistency). The English page's readout always uses a decimal comma: the capture `review/shots/fy1-2-sim-390.png` shows "$v = 15,341\,\text{km/s}$", "$d = 2,17\cdot10^{10}\,\text{km}$" and "$t = 20,1\,\text{h}$". In English the comma separates thousands, so "15,341 km/s" reads as fifteen thousand km/s, a factor of 1000 too large. It also contradicts the lesson, the inquiry and the model box, which all give $15.341\,\text{km/s}$. The slider title ("$10^{6,00}$") and the canvas labels ("$3,47\cdot10^{5}\,\text{km}$", "$1,0\,\text{px}$") have the same problem, and students read the slider title to set the values in Experiment 1. — Fix: take the decimal separator from the page language (a lang string or `document.documentElement.lang`), with a comma for fi and fi-easy and a point for en.

## Polish
- inquiry.json `simulaatio.model`, `voyager-malli.source_note`; sim.js header — the brief and the scope note give 119.7 AU (NASA/JPL) as the crossing distance. The lesson uses 119.0 AU (Burlaga et al. 2019), which is correctly sourced and self-consistent: it gives 142.6 AU for Feb 2026, against JPL's Earth distance of 143.05 AU. Tell the teacher about the deviation from the brief.
- inquiry.json `simulaatio.model`: "$15.341\,\text{km/s}$ … the value at the crossing". JPL's mission-status figure is a recent value, not the 2018 one, which was about $0.08\,\text{km/s}$ higher by the stated deceleration. "Speed relative to the Sun (JPL)" would avoid the claim. The effect on the distance is about 0.1 AU.
- lesson.md:100 (quantity figure aria-label) — says "1 cm is 40 units". The labels on the page are about 38.7 units apart per cm. The ticks and labels line up in the capture, so the figure is still to scale. Only the stated ratio is off.

## Checked
- One Python script recomputed every number from the task data: 1 AU in 499 s = 8.32 min; worked example $4.50\cdot10^{9}\,\text{km}$ and 4.17 h; 1.702 → 1.7 m²; $10^{9}\,\text{km}$ = 6.68 AU = 3340 s; 33.4/334/3340 s; 1 h ≈ 7.2 AU; 1 week ≈ 1212 AU; 1 ly ≈ 63 000 AU; transfer task 3.236 AU/a and its mistakes 3236 and $4.84\cdot10^{8}$; Saturn 79 min (distractor 0.87); Mercury 3.22 min (193 s, 0.0536 h). All agree.
- Voyager model, recomputed: 2026-01-01 gives 142.2 AU and 19.7 h (ratio 142); the 2018/2022/2026/2030 table rows give 119.0/131.9/144.9/157.8 AU and 16.5/18.3/20.1/21.9 h; solar deceleration over 2018–26 ≈ 0.08 km/s ("about 0.1" holds); the ±8 min Earth–Sun offset is correct.
- Sim scale: the Sun is 401 px, the Earth 3.7 px, the Moon 110 px from the Earth, Neptune $1.29\cdot10^{6}$ px from the Sun; c = 86.3 px/s; ruler ticks are $10^{5}$ km apart and its labels are in Gm; the light trip runs in simulated time, so the speed setting changes only the pace.
- `simState` holds `dAU`, `tLight`, `vAU` and `vTh` at the experiments' settings. Experiment 1 varies only n (the date is locked and has no effect). Experiment 2 varies only the date.
- Every choice item has exactly one correct option. The distractors are wrong and their feedback explains why correctly.
- The SI table, the luminous-intensity symbol, the Kibble balance and Planck constant caption, the prefixes figure and the magnitudes in the scale table (H atom 0.11 nm, proton 1.7 fm, ly $9.46\cdot10^{15}$ m) are correct.
- The significant-figure rules match the guardrails (230 V has three figures; set time spans are exact).
- The unit check (t = cs gives m²/s) and its stated limit (numerical factors) are correct.
- The exit ticket ($500\,\mu\text{m}$) and the explain model answers are consistent with the theory.
- The scope stays in FY1: s = ct and d = d0 + vt are used only as ready-made linear models.
