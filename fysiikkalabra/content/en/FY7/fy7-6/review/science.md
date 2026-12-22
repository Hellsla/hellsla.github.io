VERDICT: PASS
CONTENT-HASH: 095bb0e4d639e4d3

## Blocking

## Polish
- lesson.md "Formula" ($mgh = \tfrac12 mv^2 + Q$) — stated without its condition; only the worked example says air resistance is negligible — add "when air resistance is ignored" (C-level).
- inquiry.json siirto.solution Reasonableness — "8.8 m/s² … tolerable for a person" is the distance-average; with $F \propto v$ the deceleration at 25 m/s is larger — say "on average" in the check too.
- lesson.md "Eddy currents" — "the flux through the wall" reads as flux through the wall material; "through the cross-section of the tube" is the loop meant.

## Checked
- sim.js diff vs origin/main: drawing only (gradients, highlights, cushion shadow, magnet/steel shading, ring glow, arrow white edge, bar gradients, graph dot); model, motion(), fallTime(), forces, bar widths, simState and controls unchanged; `tx()` gives "1.00 m", "1.0", "0.5" on the English page (fy7-6-sim-1280.png).
- Extra before/after captures: magnet S up/N down; ring arrowheads below to the right (anticlockwise from above, field up), above to the left; $\overline F_\text{j} = \overline G$ at terminal speed; steel falls freely with $Q = 0$; traces end at 0.45 / 0.82 / 4.24 s.
- Ring and tube figure alt texts: Lenz directions recomputed with the right-hand rule; consistent with theory, misconception, exit ticket, check-1 and virhe.
- One script recomputed all numbers independently (sim by Euler ODE integration): Cu 6.68 s / 0.150 m/s / 196.0 mJ, Al 4.24 s / 0.237 m/s / 195.6 mJ, slit 0.819 s / 1.49 m/s / 173.9 mJ, plastic 0.452 s / 4.43 m/s, $mgh$ 196.2 mJ; all match lesson-answers.py, feedback and the conclusion model answer.
- Worked example: $v = 0.15$ m/s, $Q = 0.29402$ J → 0.29 J (2 s.f. justified), $E_\text{k}$ share 0.096 %, $\Delta T \approx 0.0025$ K; symbolic first.
- Pysähdy 0.059 W; tarkistus-2 42.4 → 42 mW, mistakes 4.32 and 0.518; siirto 21 kN, mistakes 25 / 9 / 42 kN, 630 kJ, 8.75 m/s².
- Energy figure to scale; copper $E_\text{k} = 0.225$ mJ shown as "0.2 mJ".
- Every choice item has exactly one correct option; distractor feedback physically right; koe-1/koe-2 lock `kappale`, vary `putki`; simState gives `aika`, `vLoppu`, `lampo`.
- Mechanisms (eddy brake weakening near standstill, induction hob, metal detector, laminated core, slit tube) correct; energy into internal energy, never "into heat"; scope within FY7.
