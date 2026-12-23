VERDICT: PASS
CONTENT-HASH: 787517b73dda5356

## Blocking

## Polish
- assets/sims/fy8/fy8-10/sim.js:99 — the pointer tip is drawn at `G.cx - 70 sin(tilt)`, which moves it towards the heavy pan. A pointer fixed rigidly to the beam would move towards the lighter pan. This is only visual — use `+ 70 sin(tilt)`.
- inquiry.json tarkistus-3 model — "hundreds of thousands or millions of times": fission 1e-3 against burning 1e-10 is about 1e7 — optionally "up to ten million times".

## Checked
- One script recomputed everything with my own formulas: hook 0.030377 u (0.759 %); 931.49 MeV (931.9 with four-figure constants); 1 g → 8.99e13 J; U-238 alpha decay 0.004583 u, 4.269 MeV, 1.93e-5; Po-210 5.408 MeV, mistakes 3734 / -5.408 / 0.005806, alpha share 5.305 MeV; C-12 92.16 MeV, wrong result 8.28e18; pysahdy 0.0990 u and 1.9 MeV; burning 4.38e-12 kg, 9.95e-11; fission 9.1e-4; exit ticket 7.85 and 8.55 MeV.
- E_B/A for the ten experiment nuclides (H-2 1.112 … Ni-62 8.795, Fe-56 8.790, U-238 7.570) and E_B (U 1801.7, Fe 492.3) match the feedback, the model answer and the sim's calc().
- The kayra point pixels match E_B/A on the stated scale. Both broken-axis bar charts are to scale (bar tops and the 3.990 / 238.040 u baselines).
- The sim computes Δm = Z m_H + N m_n − m_atom, E_B = Δm·931.5 and E_B/A. simState provides dm, EB and EBA. The experiment keys exist in NUC. With one parameter, nothing needs locking. The model box gives AME2020, the electron-binding neglect and "model values". The tilt goes the right way and is said to be exaggerated.
- The binding-energy direction (needed to break the nucleus, released when it forms) is the same in the glossary, theory, misconception section, tarkistus-1 and summary.
- Conditions are stated: Q from E_B only when the proton and neutron numbers are conserved. The β⁻ and β⁺ (2m_e) atomic-mass bookkeeping is correct. Neglecting electron binding (< 1e-3) is justified.
- Each choice item has exactly one correct option, and every distractor's feedback is right. The option sketches match their texts. In tarkistus-2 only 240 → 2×120 releases energy (about 216 MeV).
- Mechanisms are right: short-range saturation of the strong interaction, long-range Coulomb repulsion, He-4 exceptionally tightly bound.
- The scope is within FY8. Fusion and fission are deferred to their own chapter.
