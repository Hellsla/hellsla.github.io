VERDICT: PASS
CONTENT-HASH: 21b8f80214c3e906

## Blocking

## Polish

## Checked
- sim.js diff against origin/main: drawing code only (backdrop, shadows, glass, piston rings, polished rod, block sheen, shelf brackets, graph card, line glow, state halo and ring, glossy bar tracks, arrow helper). `phaseAt`, `advance`, `geometry`, `areas`, the energy accounting, the readout and `simState` are unchanged; no position, label or text changed.
- Heat arrows still point the right way: up from the hot plate into the gas while heating (`lammitys`, `lisays`) and down from the gas into the cold water while cooling (`paluuA`, `jaahdytys`, `paluuB`). The slab shows hot plate, cold water or insulation in the right phases.
- Captures `extra-1…9` (390 and 1280 px): the (V, p) path, the orange rectangle p₁ΔV and the blue hatched rectangle p₂ΔV are to scale. After cycle B, W = 100 J lies between 100 and 200 kPa. The bars Q₁ = 650 J and W + Q₂ = 100 + 550 J are equally long. The weights match p₂ and p₁ − p₂, and the upper weight ends on the high shelf.
- Latch pins show only in the isochoric phases, and the glass gradient fills only the space above the piston. The new drawing hides no quantity and adds no physical claim.
- Recomputed with my own model (monatomic ideal gas, ΔV = 2Q/(5p₁)) in one script: exp-1 ΔV = 1.00/1.50/2.00 l, ΔU = 300/450/600 J, W = 400 J. Cycle A: W = 0, Q₂ = Q. Cycle B (Q = 500 J, p₂ = 100 kPa): Q₁ = 650 J, Q₂ = 550 J, W = 100 J, η ≈ 15 %. The mistake values 400 000, 600 and 1000 are right.
- Inquiry numbers match the recomputation: kertaus 250 J; pred-1 300 J (distractors 200, 500 and 300 000); virhe 360 J; suunnittele 2000/1250/800 MW (mistakes 941 and 667); siirto 22.5 MW (31.5 and 2.57); check-2 450 J (750); check-c2 2.0 kWh with ε = 3.0. lesson-answers.py agrees.
- Worked example: η = 0.380 and 0.880, waste heat 310 MW and 60 MW, solved symbolically before substituting. Exit ticket: 100 J; 18 kW with 42 kW as waste.
- Experiments: exp-1 locks the return method and varies Q. exp-2 locks Q and p₂ and varies only the return method. The keys dV, dU, Q1, Q2, W and eta exist in `simState`, and eta is given only for a finished cycle.
- Physics: the sign convention ΔU = Q + W (W done on the gas) is the same in the theory, summary, kertaus, virhe and the sim `calc`. The heat pump's coefficient of performance is kept apart from efficiency. Electrical and total efficiency of combined production are kept apart. The second law is stated qualitatively, within the FY3 scope note (B 321).
- Heat-engine and heat-pump figures: arrow widths 60 = 24 + 36 (η = 40 %) and 60 = 20 + 40 (ε = 3) match their captions.
