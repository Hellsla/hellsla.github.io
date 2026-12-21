VERDICT: PASS
CONTENT-HASH: bf932acb319f5fe7

## Blocking

## Polish
- lesson.md:200 — the `kaavat` name "work done by an electric field" is attached to the battery's stored energy, $W = UQ$. It is the catalogue's name for the formula, so it can stay, but "energy converted by a voltage" would fit the battery better.
- sim.js readout — in free play with $U_\text{ch} < E$ and $t > 0$, the readout shows a negative "From the charger $W_\text{ch}$" and $\eta = 0\,\%$. That is physically consistent (energy flows into the charger), but nothing explains it. One clause in the howto would: "a negative energy means the energy flows from the cell into the charger".
- inquiry.json ennuste-2, the correct option's feedback — "and the charge level falls" cannot be seen in koe-2, because $t$ is locked at 0. It is true in the model (from 80 % at 3.6 V the level falls to 27 % in 4 h). Add "as time goes on", or leave it as is.

## Checked
- I recomputed every number in one script, integrating $dq/dt = (U_\text{ch} - 3.40 - 0.40q)/(R + R_\text{s})$ numerically, independently of the closed form. Koe-1 gives 2.2 / 1.47 / 0.99 / 0.66 A, $E$ 3.40 / 3.76 / 4.01 / 4.17 V and 0 / 45 / 76 / 96 %. Koe-2 gives −0.88 / −0.08 / 0.32 / 1.12 A. Koe-3 gives $t_\text{full}$ 2.01 / 1.37 / 0.87 h and $\eta$ 86 / 83 / 76 %, with 7.6 Wh stored each time. Hook: 10 % rises to 52 % in 0.5 h.
- Full charge: 9.0 Wh in and 7.6 Wh stored; the losses split 1.12 Wh in $R$ and 0.28 Wh in $R_\text{s}$, so $\eta$ = 84 %. I measured the energy-flow image's band widths in pixels: they are proportional to the energies.
- Figures: on the potential graph's vertical axis, 4.5, 3.62 and 3.40 V each sit within 1 px of their true heights. The capacity graph is to scale (0.50 A × 4 h). The current directions in the discharge/charge diagram are right.
- Worked example: 2.0 A and 3.90 V. The solution is written symbolically first, the significant figures are justified, and the check from the charger side is a real check. Leaving out $E$ would give 16.8 A.
- Find the error: 4.0 A against the student's 35 A; leaving out $R_\text{s}$ gives +14 %. Check 2: 6.0 A, mistakes 48 and 7.2 A. Transfer task: 1.68, mistakes 2.5, 2.40 and 1.75. All review options are right.
- Battery energies: 19.25 Wh, 12 : 3.7 = 3.24, 37 against 45.6 Wh, 14 Wh, 222 Wh per cell. Exit ticket: 9000 C.
- Every choice item has exactly one correct option, and each distractor's feedback is right and based on the model (constant $R_\text{s}$, a neutral battery).
- sim.js implements the stated model: charging stops when full and the protection stops discharge when empty. simState gives every measured key, and each experiment locks every parameter except the varied one.
- Limits are stated: linear $E(q)$, no diode, model values, and real CC/CV charging control described in the theory, the model box and the conclusion.
- Scope fits FY6's batteries and charging circuit, and no exponential function is taught. Guardrails hold: internal energy transferred as heat, the efficiency wording, and a neutral battery. The hash is the same at start and end.
