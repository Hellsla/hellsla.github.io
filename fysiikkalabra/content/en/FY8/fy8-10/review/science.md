VERDICT: FAIL
CONTENT-HASH: b1db32b9d8d7435a

## Blocking
- lesson.md:236, lesson.md:353, lesson.md:239: **B.** "A nuclear reaction releases energy when the total binding energy of the nuclei formed is greater", and the pysahdy's condition "equally many nucleons on both sides", hold only when the numbers of protons and of neutrons both stay the same. When A is conserved but Z changes (beta decay, which this lesson treats at lesson.md:388 ff.), the claim is false. The lesson's own table shows this: H-3 → He-3 β⁻ has E_B going from 8.48 MeV to 7.72 MeV, yet Q = +18.6 keV, because m_n > m_H. Fix: add the condition in a few words, e.g. "when the numbers of protons and neutrons do not change (as in fission, fusion and alpha decay)". Write it in both sentences and in the pysahdy task text ("equally many protons and equally many neutrons on both sides").

## Polish
- inquiry.json:354: "The peak of the graph is exactly at the mass number 60". The peak is around 56–62 (Fe-56 8.790 MeV, Ni-62 8.795 MeV). Say "at about 60".
- sim.js:1084: the red pointer swings towards the heavier (lower) pan. A pointer fixed below the pivot of a beam would swing towards the lighter side. This does not teach anything wrong about the mass defect, but the drawing is physically backwards (the sign of the pointer x-offset).
- lesson.md summary, item 4: "fusion and fission release energy" would be clearer as "fusion of light nuclei and fission of heavy nuclei", matching the body text and tarkistus-2's feedback.
- The sim's canvas and readout show decimal commas (`fmt` → `{,}`) on the English page (sim-1280 capture), unlike the lesson's decimal points.

## Checked
- One script recomputed every nuclide's Δm, E_B and E_B/A (32 nuclides), the hook (4.032980 u, 0.030377 u) and the 1 u energy equivalent (931.49 MeV; 931.9 MeV with four-figure constants). It also covered the gram (8.99e13 J), the C-12 pysahdy (0.0990 u) and the U-238 alpha decay (0.004583 u, 4.269 MeV). Everything agrees with the text and lesson-answers.py.
- Worked example: Δm = 0.030377 u, E_B = 28.30 MeV, E_B/A = 7.074 MeV. It solves symbolically first, the rounding reason is right and the check is real.
- Transfer task (Po-210): Q = 5.408 MeV. The mistakes are right: 3734 MeV (alpha mass forgotten), the sign error, and 0.005806 (mass difference left in u). The alpha's momentum share 5.305 MeV matches the measured 5.304 MeV.
- Experiments, prediction feedback and the conclusion's model answer (Ag 8.554, Pb 7.868, U 7.570, Fe E_B 492.3, U E_B 1801.7 MeV) all match. Each experiment varies only `ydin`, and simState exposes dm, EB and EBA.
- Find the error: 92.16 MeV vs 8.28e18. tarkistus-1 (deuterium 2.224 MeV). In tarkistus-2 exactly one option is correct (≈216 MeV, with a sound check of 220 MeV). tarkistus-3: 4.38e-12 kg, 9.95e-11, U-238 alpha 1.93e-5, fission 9.1e-4.
- Exit ticket: Bi 7.85 MeV vs Ca 8.55 MeV.
- Figures: all 32 curve points are within 0.25 px of their computed positions. The bar charts (massat, reaktio) are to scale within 1.2 px.
- Beta± Q formulas with atomic masses are right, and the electron binding energy (~0.7 MeV for U, <1/1000 of E_B) is fairly neglected.
- The sim implements Δm = Z m_H + N m_n − m_atom with AME2020 masses identical to lesson-answers.py, and its limits are stated in the model box.
