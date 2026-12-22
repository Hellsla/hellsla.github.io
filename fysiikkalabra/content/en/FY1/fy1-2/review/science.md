VERDICT: PASS
CONTENT-HASH: c1dfc691275bab8e

## Blocking

## Polish
- exit-ticket.json:2 — `500 µm` drops the two significant figures of `0.50 mm` (a bare 500 is ambiguous) — write `5.0·10^{2}\,\mu\text{m}`.
- assets/sims/fy1/fy1-2/sim.js:989/992 — at the Sun the slider is clamped to n = 6, so the title reads "10^{6.00} km" while the readout says d = 0 km — show the title differently when nView < N_MIN.
- lesson.md:100 aria-label — "1 cm is 40 units": the rescaled raster puts the published labels 38.7 units apart. The pencil still reads 0–12.0 cm correctly — drop the unit count.
- inquiry.json simulaatio/voyager-malli — d0 = 119.0 AU (Burlaga et al. 2019) is not the brief's 119.7 AU. I accept it: it is the published crossing distance and fits JPL's 143.05 AU (Feb 2026, from Earth) better, at 142.6 AU from the Sun — record the change in the brief.

## Checked
- Recomputed in one script: AU light time 499 s / 8.32 min; worked example 4.503·10^9 km, 4.17 h; Mercury 3.22 min (mistakes 193, 0.0536); transfer 3.236 AU/a (mistake 3236); Saturn 79 and 0.87 min; 1.70 m².
- Voyager model: 142.2 AU and 19.7 h (2026-01-01); the table rows 119.0/131.9/144.9/157.8 AU, 1.78–2.36·10^10 km, 16.5–21.9 h; ratio 142; deceleration about 0.09 km/s over 8 years; the Earth-offset bound of 8 min.
- Experiment 1: 33.4/334/3340 s and 6.68 AU. The slider sets dKm = 10^n exactly. simState has dAU, tLight, vAU and vTh. Both setups isolate n or the date.
- Distractor numbers: 7.2 AU per hour, 1212 AU per week, 63 000 AU per light-year.
- Every choice item has exactly one correct option, and each distractor's feedback names the real error.
- Simulation scale: Sun 401 px, Earth 3.7 px, Moon 1 px at 110.7 px, Neptune 1.29·10^6 px, c = 86.3 px/s, ruler 10^5 km ticks and 1 Gm labels. The speed setting changes only the pace.
- The model box states its limits: one line, semi-major axes, the enlarged probe, constant speed, signal time from the Sun.
- Theory checked: SI table, prefixes, sig-fig rules (230 V, 10 min), scale table values, the unit check and its limits.
- Scope: s = ct and s = s0 + vt as given models only. The heliopause statement matches fy1-1.
