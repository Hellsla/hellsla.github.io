VERDICT: PASS
CONTENT-HASH: 41b10bb2964cd217

## Blocking

## Polish
- inquiry.json:20 (hook `question`): the hook text does not mention the thermal camera, but the question asks what it sees. The Miksi line gives the context. — Optionally add half a sentence on the thermal camera to the hook.
- exit-ticket.json:4: "koska $c = f\lambda$ on kaikille sama" makes the equation the thing that is the same, but the same thing is the speed $c$. — Write "koska $c$ on kaikille sama ja $c = f\lambda$".

## Checked
- Recomputed in one script with my own formulas. Values: 3,0 m; 12 cm; 4,3 and 7,5 · 10¹⁴ Hz; 9,66, 9,44, 3,62 and 1,00 µm; 502 nm; 5773 K; 2,47 vs 3,22 µm; bT = 2,61 m; siirto 1072 nm (mistakes 1193 nm and 1,072); lava 1380 K = 1106,85 °C (mistakes 1380 and 1653,15). All agree with lesson-answers.py.
- Model values: peaks 966, 644, 483 and 9659 nm, with λ_max T = 2,898 · 10⁶ nm·K. The visible share is 10⁻²¹ % at 300 K and about 10⁻⁵ % at 800–900 K, so "alle 0,01 %" is correct.
- Figures, checked at the pixel level. "curves" (to scale): peaks at 483, 580 and 724 nm, heights 100, 40,2 and 13,2 MW/(m²·µm). The spectrum bar's boundaries sit right on its log scale. Wave: E and B in phase, with E × B along c.
- sim.js diff (work queue 91): drawing only. M, peak, the visible share, the colour, simState and the controls are unchanged. In the 300 K, 1000 K and 10000 K captures the scales match Planck (31 W, 12,9 kW and 1,29 GW per m²·µm).
- Experiments: `alue` is locked and only T varies. The peaks lie inside the initial ranges, and simState gives `lmax`. Each prediction and choice item has exactly one correct option, and the feedback is right.
- Physics and scope: the accelerating charge is presented as the classical model. Wien's law is stated for a black body and as approximate for real bodies. Kelvins are required. Stefan–Boltzmann appears only qualitatively. Everything stays inside FY7.
- The worked example solves symbolically first, rounds to three significant figures and uses the IAU check. The explain model answers and the exit ticket agree with the theory.
- Hash was the same at the start and the end.
