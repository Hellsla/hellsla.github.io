VERDICT: PASS
CONTENT-HASH: bc1af099d6f3d3dd

This is a delta review of the new tasks fy9-kaasut-s10 and fy9-kaasut-s11 only, re-reviewed after the fixes; the rest of the unit was out of scope.

## Blocking
None. Both earlier Blocking items are fixed:
- The s10 c model answer now says that the buoyant force stays about 18 N until the skin no longer stretches, and that air resistance only limits the rising speed (constant speed once the forces balance). The assumptions are now equal pressure and equal temperature of the helium and the air, and a skin that does not resist the expansion.
- The significant-figure criteria in s10 a/b and s11 b now accept two or three significant figures, and the s10 a answer gives the right reason ($V = 1{,}5\,\text{m}^3$ has two).

## Polish
- s10 c: the `assumptions` criterion in tasks.json still reads "temperature constant" (en: "constant temperature"), while the model answer now names equal pressure and temperature. Aligning the criterion would be clearer; a student who names either should get the point.
- s11 c: the `units_precision` criterion asks for three significant figures without a reason. It is justified because the difference from the river draught is only 2 cm; say so.
- fi-easy is now in short sentences, with the same numbers and formulas as fi; the added definitions of syväys and vapaalaita are correct.

## Checked
- I recomputed every number with my own script (not answers.py): n = 63.27 mol, m_He = 0.253 kg, rho_air = 1.223 kg/m^3, F = 18.00 N, G = 10.82 N, a = 6.51 m/s^2; with 1.29 kg/m^3, a = 7.40 m/s^2. n·M_air·g = 18.00 N. For the barge: h = 18.75 cm, h_max = 1.10 m, m_tot = 52.8 t, load 43.8 t, sea draught 1.078 m, 2.2 cm less, freeboard 0.42 m. All agree with the solutions.
- Physics: the ideal gas law, Archimedes' law in air, the accelerated system (skin + instrument + helium), the force diagram (G and F only), the floating condition. The c claim ($\rho V = nM_\text{air}$) is correct and derived symbolically.
- The 1.29 note is now only in `calculation` (no double penalty). Points add up (5+6+4, 4+5+6), the model answers earn every criterion, and the alternative methods are listed.
- The data are realistic, and the tasks are original (not YTL text).
