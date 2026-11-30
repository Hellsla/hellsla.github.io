VERDICT: FAIL
CONTENT-HASH: b1db32b9d8d7435a

## Blocking
- lesson.md:236, lesson.md:353, lesson.md:239: **B.** Three places teach that a nuclear reaction releases energy when the products' total binding energy is greater: lines 236 and 353 say it outright, and the pysahdy (line 239) puts its condition as "equally many nucleons on both sides". The claim holds only when the numbers of protons and of neutrons both stay the same. It fails in beta decay, which this lesson teaches (line 388 ff.). Example from the lesson's own table: H-3 → He-3 β⁻ has E_B going from 8.48 to 7.72 MeV, yet Q = +18.6 keV. Fix: add "when the numbers of protons and neutrons do not change (fission, fusion, alpha decay)" in all three places.

## Polish
- inquiry.json:354: "the peak is exactly at the mass number 60". It is near 56–62, so write "about 60".
- sim.js:1084: the pointer swings towards the heavier pan. A pointer fixed below the pivot would swing towards the lighter pan.
- lesson.md summary, item 4: write "fusion of light nuclei and fission of heavy nuclei".

## Checked
- One script recomputed Δm, E_B and E_B/A for all 32 nuclides. It also recomputed the hook, 1 u = 931.49 MeV, the 1 g example, the C-12 pysahdy and U-238 alpha (4.269 MeV). All match the text and lesson-answers.py.
- Worked example: 0.030377 u, 28.30 MeV, 7.074 MeV. It solves symbolically first, and its rounding and check are sound.
- Transfer (Po-210): 5.408 MeV. The three mistake values (3734 MeV, the negative sign, 0.005806) are right. The alpha's share, 5.305 MeV, agrees with the measured 5.304 MeV.
- Experiments, prediction feedback and conclusion values all match. Each experiment varies only `ydin`, and simState gives dm, EB and EBA.
- Find the error (92.16 MeV vs 8.28e18) and tarkistus-1 (2.224 MeV) are right. In tarkistus-2 exactly one option is correct. tarkistus-3: 4.38e-12 kg, ratio 9.95e-11, 1.93e-5 for U-238 alpha, 9.1e-4 for fission.
- Exit ticket: Bi 7.85 MeV, Ca 8.55 MeV.
- Figures: the 32 curve points are within 0.25 px of their computed positions. The massat and reaktio bar charts are to scale within 1.2 px.
- The β± formulas with atomic masses are right, and neglecting the electrons' binding energy (~0.7 MeV for U) is fair.
- The sim implements the lesson's model with the same AME2020 table, and its model box states its limits.
