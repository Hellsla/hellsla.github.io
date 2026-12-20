VERDICT: PASS
CONTENT-HASH: 868a48c752966a77

## Blocking

## Polish
- inquiry.json ennuste-1, correct option — "yksi havainto ei kerro, missä kohdassa janaa" holds only when the arrival-time difference is not measured; the lesson itself says time-of-flight PET narrows it to a few cm. The feedback states the condition, the option does not — add "kun saapumisaikojen eroa ei mitata" to the option text.
- lesson.md:335 — "noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna" uses the most energetic visible photon (3,3 eV), while tarkistus-2 uses 2 eV (2,6·10^5). Both are defensible, but they read as two different numbers — say "violetin valon fotoniin" or use the same reference.
- lesson.md:124 — "volframilla ne ovat noin 59 keV:n kohdalla": only Kα is at about 59 keV, and Kβ is at about 67 keV — write "noin 59 ja 67 keV:n kohdalla" or "voimakkaimmat noin 59 keV:n kohdalla".

## Checked
- Recomputed everything in one script: HVLs from the XCOM μ/ρ (3,37 and 1,15 cm at 60 keV), the 20 cm transmissions (0,05 %, 1,6 %, 3,3 %), the ratios 6,7 and 2,2, the worked example 3,59 → 3,6 (also with 2^1,845), E = m_e c² = 511 keV, f = 1,24·10^20 Hz and its mistakes (1,24·10^17, 7,71·10^38), the transfer task 772 MBq and its mistakes 116,6, 600 and 304,8, the error-spotting numbers (0,36 · 0,15 ≈ 0,054), TT 80×, ToF 0,3 ns → 4,5 cm and 0,40 ns → 6,0 cm, Tc 6,3 %, Am −1,6 %, 25 kGy → 6 K, lead 15× thicker.
- Simulation in the browser: simState at N = 10/20/50/200/1000 gives 18,4/4,0/1,4/0/0 cm and 10/5/26/25,5/27,8 %. These are identical to lesson-answers.py and to the numbers in ennuste-2, the model answer and sim-spec. The singles mode gives no image (virhe −1).
- sim.js back-projection, the seeded generator, the LOR geometry and the share-through-tumour line agree with the model, calc and howto boxes. The limits are stated: no attenuation, scatter, randoms, positron range or ToF, and a 2D ring.
- The model box's "monikymmenkertainen pitoisuus": the peak is about 44× the background (25 % in a σ = 0,8 cm Gaussian against 75 % over 528 cm²).
- koe-1: kohde and ilmaisu are locked and N is varied, so the setup isolates N; the measured keys virhe and osuus exist in simState.
- Every choice item has exactly one correct option, and every distractor's feedback is physically right (ennuste-1/2/3, kertaus, interpret, virhe, tarkistus-1).
- Attenuation layers: the multiplicative model and the narrow-beam, mean-energy condition are stated. Annihilation is near rest with ~zero momentum, so there are two equal back-to-back photons.
- Radiotherapy figure numbers (5 × 0,40 = 2,0 Gy) and the simplification paragraph; 60 Gy/30 × 2 Gy.
- Säteilylaki principles; the worker limit of 20 mSv/a; no dose limits for patients.
- Exit ticket, summary and theory agree (coincidence → LOR, ToF a few cm, optimisation).
