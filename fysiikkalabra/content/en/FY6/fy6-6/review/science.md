VERDICT: PASS
CONTENT-HASH: 745290034813e663

## Blocking

## Polish
- inquiry.json johtopaatos model — "$P_2$ did not keep growing" suggests that $P_2$ first rose. With the suggested rows it only falls: $9.0$, $8.0$, $5.76\,\text{W}$ for $R_2 = 4$, $8$, $16\,\Omega$, because the maximum is at $R_2 = R_1$. — Write "so $P_2$ decreased". This is wording only; no wrong number is taught.
- lesson.md:206 — the formula label says "power consumed in a conductor", but the line under it says that P = UI holds for any component (motor, battery being charged). — Write "power of a component".
- lesson.md:142 — "the powers add up to the power UI given by the source" depends on ideal wires. That is stated in the sim's model box but not here. — Add "(ideal wires)" if wanted. This is a C-level simplification.

## Checked
- One script recomputed every number with my own formulas, and all agree: toaster 58.8 Ω, 3.91 A, cord 0.77 W, ratio ≈ 1200; the three pysähdy items; series and parallel 4/8 Ω at 12 V (1.0 A, 4.0/8.0/12 W; 36/18/54 W) and the rows for R2 = 4 and 16 Ω; worked example 9.6 W, 4.8 W, 4320 J; kettle 37.24 min and the mistake values 77.6, 447 and 2235; cord 12.8 W with mistakes 1.6 and 320; bulbs 1322.5 Ω and 529 Ω; exit ticket; recap.
- Definitions and mechanism: P = UI built from J/C · C/s; Joule's law derived through Ohm's law; collisions pass energy into internal energy, which is transferred as heat. No "into heat" wording.
- Conditions are stated where used: constant R for "doubling the current gives 4× the power" and for rated power at a lower voltage; RI² with the same current and U²/R with the same voltage; no state change and no losses in the kettle task; check 1 asks about the bulbs lit at their rated voltage.
- Worked example: solved symbolically first, conversions right, 2 sig figs justified by the data, and the reasonableness check UI = 14.4 W is a real check.
- Figures: in the bar chart (7.75 px/W) and the P(I) graph (153.5 px/A, 5.95 px/W) every bar, point and curve end is to scale. The energy figure has current from + through R to −. The levelling-off graph is labelled schematic.
- sim.js implements the stated model: series and parallel solutions, ΔT = PΔt/(cm), an exact stop at 80 °C, and a full bar of 72 W, the largest possible power (12 V, 2 Ω in parallel). The wiring and the conventional-current arrows are correct in both connections (code and the 1280 px capture). The source's long plate is +.
- The model box states that the source and wires are ideal, R is constant, there are no losses (hence the linear rise) and that real heating slows down. It does not mislead about the levelling off.
- Experiments koe-1 and koe-2 lock U, R1 and the connection and vary only R2 (the 2–20 Ω range holds 4, 8 and 16 Ω). Every measured key is in simState.
- Predictions 1–2, find-the-error and check 1 each have exactly one correct option. Every distractor is wrong, and its feedback has the right physics and numbers.
- The explain model answers, criteria, summary and exit ticket agree with the theory. The scope is within FY6 "sähköteho ja Joulen laki".
