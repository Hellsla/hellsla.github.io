VERDICT: FAIL
CONTENT-HASH: 0d3303789f603fc3

This is a delta review of the new tasks fy9-kaasut-s10 and fy9-kaasut-s11 only; the rest of the unit was out of scope.

## Blocking
1. **s10 c, model answer (A, causality).** The sentence "Pallo jatkaa nousua samalla nosteella, kunnes ilmanvastus tasapainottaa voimat tai kuori ei enää veny." says the constant buoyant force lasts only until drag balances the forces. Air resistance does not change the buoyant force, and when the forces balance the balloon keeps rising at a constant speed. It does not stop. The same applies to the English text: "The balloon keeps rising with the same buoyant force until air resistance balances the forces or the skin no longer stretches." Replace it with: the buoyant force stays $\approx 18\,\text{N}$ until the skin can no longer stretch; air resistance only limits the rising speed: once it balances the net upward force, the balloon rises at a constant speed.
2. **Significant figures in the rubrics (B, assessment).** (a) s10 a: the answer says "three significant figures like the given values", but $V = 1{,}5\,\text{m}^3$ has two, and the `units_precision` criterion asks for three. (b) s10 b: `units_precision` asks for three significant figures, but the solution itself says two or three (because of $0{,}85\,\text{kg}$). (c) s11 b: `units_precision` asks for three significant figures, but $4{,}0\,\text{m}$ and $9{,}0\,\text{t}$ have two, and s11 a argues exactly that. With these criteria, a correct $0{,}25\,\text{kg}$, $6{,}5\,\text{m/s}^2$ or $44\,\text{t}$ loses a point. Fix: in s10 a/b and s11 b, write "two or three significant figures" in the criterion, and correct the s10 a answer sentence. s11 c may keep three significant figures, but give the reason: the difference from the river draught is only 2 cm.

## Polish
- s10 c: $\rho_\text{ilma} V = nM_\text{ilma}$ needs only that the helium has the same pressure *and the same temperature* as the surrounding air. The temperature does not have to stay constant. The `assumptions` criterion and the model answer ("in reality the temperature falls") could suggest that cooling alone breaks the result. Better: name equal p and T as the key assumptions, and note that the volumes of the skin and the instrument are neglected.
- s10 b: using $1{,}29\,\text{kg/m}^3$ costs a point under both `calculation` and `units_precision` (a double penalty); move the density point to one criterion.
- s11 c substitution (en solutions.md) writes `\rho_\text{meri} A`; everywhere else the English text uses `\rho_\text{sea}`. Change it to `\rho_\text{sea}`.

## Checked
- I recomputed every number with my own script (not answers.py): n = 63.27 mol, m_He = 0.2531 kg, rho_He = 0.169 (13.8 % of air), rho_air = 1.2232 kg/m^3, F = 18.00 N, G = 10.82 N, ratio 1.66, a = 6.51 m/s^2. For the barge: h = 18.75 cm, h_max = 1.10 m, m_tot = 52.8 t, load 43.8 t, sea draught 1.0784 m, 2.16 cm less, freeboard 0.422 m. All agree.
- Physics: the ideal gas law, Archimedes' law in air, the system (skin + instrument + helium) for Newton II, the force diagram (G and F only), the floating condition and $V_\text{syrj} = Ah$. The c claim holds and is derived symbolically.
- Points add up (5+6+4, 4+5+6), and the model answers earn every criterion (apart from Blocking 2). The alternative methods (from n, from V_syrj) are listed.
- The data are realistic, and the tasks are original (not YTL text).
- The three languages have the same numbers, formulas and structure; the Finnish section headings are the house convention.
