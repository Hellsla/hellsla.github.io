VERDICT: PASS
CONTENT-HASH: 5031c2f6a4fc8722

## Blocking

## Polish
- lesson.md:167 — "Jos tie on liukas, lepokitka ei riitä tähän" reads as if a slippery road always loses grip; the sim itself holds ice at low speed (5 m/s, r = 50 m: needed 0,5 m/s² < μ0g ≈ 0,98 m/s²). B, Minor — add the condition: "Jos tie on liukas ja vauhti liian suuri, lepokitka ei riitä tähän."
- inquiry.json siirto solution, Järkevyys — $\tfrac{(15{,}3\,\text{m/s})^2}{12{,}0\,\text{m}} = 19{,}5\,\text{m/s}^2$, not "≈ 19,6". The value 19,6 comes from the unrounded 15,34. A, Minor — use 15,34 in the check, or write ≈ 19,5 ≈ 2g.
- sim.js topView, `La` uses `M.a` — when the grip fails and the car is paused on the track, the orange $\overline{a}_\text{n}$ arrow is drawn for μ0g, but the readout shows $a_\text{n} = v^2/r$, so the two disagree. Minor — draw the arrow for `M.an` while `mode === 'rata'`.

## Checked
- I recomputed every number in one script with my own formulas: worked example (15 m/s; 5,0 m/s²; 6000 N; μ0 ≥ 0,5097 → 0,51, rounded up as a "vähintään" value should be); pred-1 3,0 → 12 kN against 11,8 kN; pred-3 ratio 0,920; exp-1 19,81 m/s with mistakes 22,15 and 392,4; siirto 15,34 m/s with mistakes 18,79 and 10,85; check-2 148,0 N with mistakes 47,12 and 294,3; check-3 0,765 N against G = 1,67 N. All of them match lesson-answers.py.
- The "kuvaaja" graph is to scale: the pixel positions of (10; 2), (20; 8), (30; 18) and (30; 9) fit the axes.
- The "muutos" figure: going counterclockwise, Δv = v₂ − v₁ points down, the same way as a_n at the midpoint of the arc. The text's limit argument for the instantaneous direction is right.
- The "kaarre", "nyppyla" and "esimerkki" force diagrams show only the road's and Earth's forces. The arrows have the right relative lengths (F_μ ≈ 0,51 G; hilltop N ≈ 0,6 G, dip N ≈ 1,4 G, which fits the same v²/r = 0,4 g). Acceleration is drawn apart in orange.
- The virhe figure (N 60 + F_kp 40 = G 100) has only the intended error. In valitse a–d, a is the only correct option, b, c and d each have exactly one error, and every feedback is right.
- The sim matches the lesson's model (N = mg, F_μ = min(mv²/r, μ0mg)). The slide radius is v²/(μ0g): it stays on the asphalt at 20 m/s (max 51,9 m < edge 57,3 m) and leaves at 25 and 30 m/s, as the spec and exp-1 say. The slide simplification is stated in `model`.
- The exp-1 and exp-2 setups lock r, m, pinta and v correctly and vary one parameter. simState exposes an, Ftarve, Fmax and pito.
- Terminology follows the guardrails (lepokitka, "täysin kehittynyt lepokitka eli lähtökitka"). No angular quantities are used, which matches the scope. Centrifugal force is presented only as a pseudo-force in a rotating frame.
- The exit ticket (9× at 3× speed; $N = m(g - v^2/r)$) and the explain model answers agree with the theory.

## Scores
- Physics accuracy: 5 — no errors in models, numbers, directions or causal explanations; the three findings above are Minor.
- Internal consistency (physics): 4 — theory, sim, inquiry and exit ticket agree, apart from the Minor slippery-road wording and the sim arrow mismatch.
- Severities: polish 1 Minor (B); polish 2 Minor (A); polish 3 Minor.
