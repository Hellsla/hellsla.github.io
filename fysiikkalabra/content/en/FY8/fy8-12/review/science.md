VERDICT: PASS
CONTENT-HASH: 09416bd473bec29b

## Blocking

## Polish
- lesson.md:297 — "radiation used … in medicine only ionises …; its energy is not enough to change nuclei": high-energy radiotherapy photons (15–18 MV linacs) do cause slight photonuclear activation. Limit it to "conventional sterilisation and X-ray imaging".
- inquiry.json:64 — the alpha source behind aluminium gives 9 pulses (the sim's first seeded count). Against a background mean of 4, P(N ≥ 9) ≈ 2 %, so a student who compares with "about 4" may doubt the claim "background level within random variation". Say a single reading this size can still be background.
- sim.js `plan()` — absorbed gamma photons are drawn stopping inside the plates. The text says absorbed or scattered out: a fair simplification; mention scattering in `model`.

## Checked
- One script recomputes the lesson's numbers with my own formulas: 60 keV / 12.6 eV = 4762 → at most 4.7·10³ (rounded down, correct); Am-241 1.6·10⁵ ion pairs; 4.0 MeV → 1.2·10⁵; worked example 23.77 → 24 mm with a real 4/5 half-value-thickness check; transfer task 5.57 % and its mistakes 84.7 / 94.4 / 12.0 %; m_α/m_e ≈ 7290.
- Half-value thickness table (Pb 5.5, Fe 12, Al 34, concrete 39, water 81 mm at 662 keV) agrees with XCOM-scale μ/ρ; "concrete about seven times thicker" (39/5.5 = 7.1) is right.
- Figures: the energy axis's log positions (12.6 eV, visible band, 60 keV, 662 keV) are right; the attenuation graph's to-scale points (5.5/11/16.5 mm at 1/2, 1/4, 1/8; Al 0.60 at 25 mm) are right; the check figure has 800 → 400 at 12 mm and 200 at 24 mm.
- Sim's JS generator (run in node) reproduces every model value quoted in the predictions, conclusion and spec (5/550/577; 9/4/535; 590/332/175/89/57); lesson-answers.py agrees.
- Sim physics matches the `calc` box: alpha T = 0; beta e^(−6.6x) with the 1.1 g/cm² cutoff, so 5 mm Al (1.35 g/cm²) stops it; gamma uses half-value thicknesses (paper 100 mm is plausible). Its limits are stated.
- Experiments: each locks the barrier and n (or the source and barrier) and varies one parameter; `simState.pulssit` gives the measured key; n is in mm for Al and Pb, matching koe-3's units.
- Every choice item has exactly one correct option, and every distractor's feedback gives a correct reason.
- Interaction table and dominance ranges (water <0.03 MeV and 0.03–25 MeV; lead <0.5 MeV and 0.5–5 MeV; pair production at 1.022 MeV) are correct.
- Mechanisms correct: equal-size GM avalanches, direct and radical DNA damage, internal alpha harm, hydrogen moderation.
- Scope fits the FY8 central content on types of ionising radiation and their biological effects. The exit ticket and summary agree with the theory.
