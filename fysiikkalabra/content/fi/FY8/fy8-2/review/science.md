VERDICT: PASS
CONTENT-HASH: 581116e16614012c

## Blocking

## Polish
- lesson.md:106: "luovuttaa osan energiasta pienin askelin lämpönä molekyylin värähtelyihin" mixes up two terms. Energy that goes into the molecule's own vibrations is internal energy, and only after that does it move as heat to the surroundings (guardrail "Heat is energy in transfer"). Suggested fix: "osa energiasta muuttuu pienin askelin värähtelyjen sisäenergiaksi, joka siirtyy lämpönä ympäristöön". The summary already says "sisäenergiaksi".
- inquiry.json:342 (siirto solution, Periaate): "lähetetyn fotonin energian ja lämmön summa". The task asks for "sisäenergiaksi jäävä energia", so for consistency write "…ja väriaineen sisäenergian muutoksen summa".

## Checked
- I recomputed every number in one script with my own formulas (h, c and e as in the lesson; E_n = −13,6 eV/n²), and all of them agree with lesson-answers.py. That covers Balmer 656/486/434/410 nm with gaps 170/52/24 nm, Lyman 122–94 nm with 10,2 eV, 7→2 at 397 nm, both pysähdy tasks (1,90/2,48/3,40 eV; −2,6 eV still bound), the worked example (3,1039·10⁻¹⁹ J, 1,9375 → 1,94 eV), kertaus (1,91/3,02 eV), the Etsi virhe item (1,05·10⁻²⁵ "m" vs 656 nm), siirto 0,722 eV and its mistakes (9,92/3,06/2,34/−0,722), check 2 at 2,27 eV and its mistakes (3,64/0,440), CO₂ 15 µm = 0,083 eV, and visible light at 1,65–3,26 eV.
- Models and conditions: an absorption needs an exact energy difference, within the line width, which is stated. Ionisation is named as the one exception. Absorption lines come only from occupied states: cold gas absorbs only in the UV, and the hot solar atmosphere gives the dark Hα line. The exit ticket's fluorescence condition (one photon in, one out, no outside energy) is stated, and anti-Stokes emission is named as the exception.
- Spectra figure: the axis is to scale at 1 px/nm, and the four line centres sit at 410/434/486/656 nm in both the emission and the absorption strip. Levels figure: the energy axis is to scale, and the 122 nm absorption is 1→2. Fluorescence figure: 3,40 and 2,38 eV are correct for 365 and 520 nm, and the arrows are roughly to scale.
- Tunnista: the lamp figure shows only Hg lines (405, 436, 546, 577/579). The NIST values for H, He, Na and Hg are correct, and exactly one option is correct.
- Predictions 1 and 2, the Etsi virhe item and checks 1 and 3: exactly one option is correct each time, and every distractor's feedback gives the right physics.
- sim.js uses the lesson's model, λ = hc/ΔE with the same constants. Pairs with n_y ≤ n_a are disabled. simState provides dE and lam. Koe-1 (emission, n_a = 2 locked) and koe-2 (absorption, n_a = 1 locked) each isolate n_y, and the captures show 1,89 eV/656 nm and 10,20 eV/122 nm. The sim's limits are stated: one atom, no brightness modelled, and the levels are given data.
- The greenhouse box is consistent: vibrational gaps of 0,08–0,5 eV are IR, re-emission goes in every direction, and the text makes no claim beyond the FY8 scope.
- Scope: E_n is given as data with no Bohr derivation, which fits the FY8 notes. The fluorescence experiment and spectrum measurement are covered.
- The content hash was 581116e16614012c at both the start and the end of the review.
