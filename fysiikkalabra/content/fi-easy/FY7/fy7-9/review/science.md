VERDICT: PASS
CONTENT-HASH: c0698240f43bd38f

## Blocking

## Polish
- exit-ticket.json:4 — "koska $c = f\lambda$ on kaikille sama" says the equation is the same for all, but what is the same is the speed $c$ — "koska $c$ on kaikille sama ja $c = f\lambda$".
- inquiry.json:20 (hook) — the question asks what the thermal camera sees, but the hook text does not mention one — optionally add half a sentence about it.
- inquiry.json:541 (sim `calc`) and tarkistus-2 solution — "$t = T - 273{,}15\,\text{K}$" mixes units (the result reads as kelvins) — write it as a number-value relation, e.g. $\{t\}_{°C} = \{T\}_K - 273{,}15$, or say it in words.

## Checked
- Round 1 Blocking item fixed: the ennuste-huone feedback now says "Kivi säteilee pääosin infrapunaa." This matches the correct option, the theory ("lähes pelkästään infrapunaa") and the continuous spectrum.
- I recomputed every number in one script with my own formulas, using Wien's exact x = 4,965114 for the Planck peak, independent of the golden-section search. lesson-answers.py and the text agree: 3,0 m; 12 cm; 4,3 and 7,5 · 10¹⁴ Hz; 9,66, 9,44, 3,62 and 0,999 µm; 502 nm; 5773 K; 2,47 vs 3,22 µm; 2,61 m; 1072 nm (mistakes 1193 and 1,072); 1106,85 °C (mistakes 1380 and 1653,15); model peaks 966, 644, 483 and 9659 nm, and λ_max T = 2,898 · 10⁻³ m·K.
- Visible shares: 7 · 10⁻²² % at 300 K, so "alle 0,01 %" is true; 9 · 10⁻⁶ % at 800 K; 7,0 % at 2700 K; 43,9 % at 5800 K.
- The curves figure is to scale. The peaks sit at x = 189,8, 207,9 and 234,7 px and the heights are 100,1, 40,2 and 13,2 MW/(m²·µm). The visible band runs from 380 to 750 nm.
- Spectrum figure: the log scale is 32,5 px per decade, and every band edge (1 m, 1 mm, 750 nm, 380 nm, 10 nm, 0,01 nm) and the enlarged band ticks are at the right place.
- Wave figure: E and B are in phase, and E × B points along +x in the oblique drawing. Antenna figure: E is parallel to the antenna and reverses every half wavelength, and λ is marked between like crests.
- sim.js uses Planck's law with exact SI constants. λ_max is found from the curve, and the visible share is computed against σT⁴. The 300 K (31 W/(m²·µm) at about 9,7 µm) and 1000 K (≈13 kW/(m²·µm) at 2898 nm) captures match my values. The drawing change did not touch the physics, and the IR arrows shown at every T are correct.
- koe-1 and koe-2 lock `alue` and vary only T. The slider (200–10 000 K, step 100) reaches every requested value, and simState gives `lmax`. The sim box states the model's limits: an ideal black body, no reflected or ambient radiation, model values.
- Every choice item has exactly one correct option, and each distractor's feedback gives the right reason. The explain model answers (factor ≈ 19, 9,4 µm, 8–14 µm camera band) and the exit ticket's 1/3 agree with the theory.
- The worked example solves symbolically first, converts units correctly, uses 3 s.f. from 502 nm and checks the result against IAU 5772 K. The scope (Planck only named, Stefan–Boltzmann only qualitative ×16, photon left to FY8) fits the FY7 scope.
- The hash was the same at the start and at the end.
