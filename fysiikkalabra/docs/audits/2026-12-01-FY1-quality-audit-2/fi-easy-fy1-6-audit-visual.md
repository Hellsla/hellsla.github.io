VERDICT: PASS
CONTENT-HASH: 94f5035d13fe705d

## Blocking
- none (no Critical or Major defect found)

## Findings (audit)
- [Minor] `lesson.md` figure `free-fall` (fig-3-390, theory-1280-1) — the label `$t = 0\,\text{s}$` sits tight against the ball holder, and `$v=0$` is close to the ball. Evidence: capture shows the "s" touching the holder. Fix: move the t = 0 label 8–10 px left.
- [Minor] Simulation readout (sim-390) — "B: nopeus $v = 0\,\text{m/s}$, $v : t$ ei ole vielä määritelty" is hard for an S2 reader at t = 0 (an undefined ratio nobody asked for). Fix: show `$v : t$` only once $t > 0$, or word it "nopeus jaettuna ajalla: ei vielä laskettavissa".
- [Minor] Kaava blocks in the exercise solutions (6-2, 6-3, 6-18 captures) — in `\dfrac` chains the fraction `Δv/Δt` almost touches the next row `= v/t`; line spacing is cramped. Fix: shared aligned-block row spacing (templates), not per lesson.

## Checked
- fig-3, fig-4, fig-5 at 390 px (free-fall, same-fall, vt-graph); top-390, example-390-1, sim-390; intro-1280, theory-1280-1 (figures beside text); exercise captures 1280 (L1 part 1–2, L2 part 3, L3 part 1, 3) with figure `apple`. Hero seen in top-390/intro-1280.
- Not opened separately: contact sheets, inquiry-stage and experiment captures, the exit ticket, `two-planets`, `light-gates`; the judgement on them rests on source text and the checks in the packet.

## Notes
Figures follow the palette (velocity blue throughout; no force or acceleration vectors, so no colour clash). Units are LaTeX everywhere I read; case endings correct ("$3{,}00\,\text{s}$:n"). Alt texts are full and say "mittakaavassa". Selkeä suomi text: short, concrete, consistent terms (putoamiskiihtyvyys, vapaa pudotus, kiihtyvyys); no mechanical stacked phrases beyond an acceptable plain-language cadence.

## Scores
illustrations 4 · typography 4 · Finnish 4 · accessibility 4
