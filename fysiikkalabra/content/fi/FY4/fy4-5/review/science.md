VERDICT: PASS
CONTENT-HASH: ef8ccb3e77943add

## Blocking

## Polish
- assets/sims/fy4/fy4-5/sim.js:24 — at 40 kg on a phone (stacked layout) the weight's tip is at y = 826 of 830, so the label G is pushed back onto the arrowhead and is hard to read — make the panel about 30 units taller or use a slightly smaller scale.
- assets/sims/fy4/fy4-5/sim.js:60 — in build mode the directions criterion ("Jokainen voima osoittaa … oikeaan suuntaan") gets ✓ even when an extra friction arrow points at 300° or a needed force is missing, because only the correct forces drawn are compared — tick it only when the set of forces is also right, or word it "piirretyt oikeat voimat".
- inquiry.json:386 (hissi-a) — the rectangle of the correct option is visibly darker beige than those of the three wrong ones, a cue unrelated to physics — use the same fill in all four.
- inquiry.json:75 (kertaus and pred-1 option figures; `pinta 0` in the solutions) — the force diagrams draw the hatched surface, although lesson.md:76 says "voimakuvioon piirretään vain suorakulmio ja voimat" — leave the surface out or allow it in the text.

## Checked
- All numbers of the worked example, exp-1, aineisto, siirto, check-2 and check-3 and every listed mistake value recomputed independently: all agree.
- Rounded answers lie inside the tolerances; rounding reasons name the limiting datum.
- Theory: eight steps, ΣF = ma by components, normal force, friction and tension directions, YTL statements against the packet's exam table.
- Worked-example diagram: arrow lengths G, N, T, Fμ at one scale (1.15 units/N), angle 35°.
- All force figures viewed: directions, names, proportions, balloon (buoyancy = G + N), check-3 model (N > G, Fμ = F cos 30°); each deliberately wrong option has the intended error.
- Choices: exactly one correct option each; feedback physics right; third-law pairs right in check-1.
- Sim run at 390 and 1280 px, pull and push, five settings: N, F_x, F_y, a match my formulas, ΣF_y = 0, N > 0 even at 150 N, 80°, 20 kg.
- Build mode run by dragging: correct diagrams pass all three criteria; extra friction, "liikevoima" and a missing N are rejected by the forces criterion.
- exp-1 and exp-2 lock F, m and the situation and vary only α; the measured keys exist; frictionless model stated.
- Exit ticket and explain model answers agree with the theory.
