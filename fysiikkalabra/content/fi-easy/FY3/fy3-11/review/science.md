VERDICT: PASS
CONTENT-HASH: 19899757ed4fd062

## Blocking

## Polish

## Checked
- Simulation change (`git diff origin/main -- lessons/FY3/fy3-11/sim.js`): drawing only. It adds a backdrop, contact shadows, the plate's glow and heating element, water ripples, glass and particle glints, piston rings, a shaded rod, block sheen, wooden shelves with brackets, a white card behind the graph, a glow under the path, a halo or ring on the state point, and glossy bars. `phaseAt`, `advance`, `go`, `geometry`, `areas`, `par`, the readout, `simState` and the adapter are unchanged, so no model value can differ.
- Heat arrows (the new `arrow()`) point up from the hot plate into the gas and down from the gas into the cold water. They use the Q and Q₂ colours as before. The latch pins still show only in the isochoric phases (jäähdytys, lisäys).
- The graph card (x 246–597, y 6–272) is drawn under the gridlines, areas and path. It covers nothing in the cylinder (the right shelf ends at x ≈ 235) or the bars (y ≥ 294).
- Captures extra-2, -4, -6 and -9 at 1280 px: the lämmitys rectangle p ΔV; in A the return at 200 kPa with blue hatching over the orange; in B the isochoric drop to 100 kPa with the upper block on the high shelf; at the end the net rectangle W = 100 kPa · 1,0 l with the hatched part below it. In the last capture the bar W + Q₂ equals Q₁.
- Recomputed in one script with my own model (monatomic, ΔV = 2Q/(5p₁)): exp-1 rows ΔV = 1,0/1,5/2,0 l, ΔU = 300/450/600 J, W = 200/300/400 J (answer 400, mistake 600 = p·3,0 l). Exp-2: A Q₁ = Q₂ = 500 J, W = 0; B Q₁ = 650 J, Q₂ = 550 J, W = 100 J, η ≈ 15 %. These match every feedback in pred-2, the exp-2 question and the model answer of `johtopaatos`.
- Other numbers recomputed: kertaus ΔU = 250 J; pred-1 300 J; virhe ΔU = 360 J; suunnittele 2000/1250/800 MW (pump 60 MW; mistakes 941 and 667 are right); siirto 22,5 MW; check-2 450 J; worked example 38,0 % / 88,0 %, 310 MW / 60 MW; exit ticket 100 J, 18 kW, 42 kW; check-c2 2,0 kWh and ε = 3,0 (lesson-answers.py agrees). Heat-engine figure: 24/60 = 40 %.
- Sign convention: ΔU = Q + W with W done on the gas, and W = −pΔV for expansion. It is the same in the theory, the summary, kertaus, virhe and sim calc.
- Model limits stated in the sim's `model` box (frictionless massless piston, no air above it, no heat losses). The second law is treated qualitatively and no cycle is calculated, which fits the slot note.
- Content hash `reviews.py hash fy3-11 --lang fi-easy` = 19899757ed4fd062 at the start and at the end.
