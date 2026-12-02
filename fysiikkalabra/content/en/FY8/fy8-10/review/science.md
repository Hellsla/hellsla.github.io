VERDICT: PASS
CONTENT-HASH: 2d3f80de5e49098b

## Blocking

## Polish
- inquiry.json:354: "the peak is exactly at the mass number 60". The peak is at A = 56–62, so write "about 60".
- lesson.md:236, 239, 353: the parenthesis "(fission, fusion, alpha decay)" lists fusion as a reaction that keeps the proton and neutron numbers. That holds for D–T fusion but not for the Sun's p–p chain, where protons become neutrons.
- sim.js:1084: the pointer swings towards the heavier pan. A pointer fixed below the pivot would turn with the beam and swing towards the lighter pan.
- lesson.md:364 (summary): write "fusion of light nuclei and fission of heavy nuclei".

## Checked
- Round 1 blocking item is fixed. Lines 236, 239 and 353 now state the condition (proton and neutron numbers unchanged).
- One script recomputed Δm, E_B and E_B/A for all 32 nuclides. It also recomputed: hook 0.030377 u; He-4 0.759 % and U-238 0.813 %; 1 u = 931.49 MeV (four-figure constants give 931.9); 1 g gives 8.99e13 J; C-12 0.0990 u; 0.0020 u gives 1.9 MeV; U-238 alpha 0.004583 u, 4.27 MeV. All match.
- Worked example: 0.030377 u, 28.30 MeV and 7.074 MeV.
- Transfer (Po-210): Q = 5.408 MeV. The mistake values (3734, −5.408, 0.005806) are right, and the alpha's share, 5.305 MeV, agrees with the measured 5.304 MeV.
- Predictions, experiments and conclusion: every model value matches. Exactly one option is correct in each. Each experiment varies only `ydin`, and simState gives dm, EB and EBA.
- Find the error: 92.16 MeV against 8.28e18 is right. Tarkistus-1: D binding energy 2.224 MeV. Tarkistus-2: one correct option; the fission release of about 216 MeV fits "about 200 MeV".
- Tarkistus-3: 4.38e-12 kg and ratio 9.95e-11. Against U-238 alpha (1.93e-5) and U-235 fission (9.1e-4), "hundreds of thousands or millions" holds. Exit ticket: Bi 7.85 MeV, Ca 8.55 MeV.
- Figures: the 32 curve points are within 0.2 px of their computed positions. The massat and reaktio bars are to scale within 1 px, and each broken axis is declared.
- β± with atomic masses is right. Leaving out electron binding (under 1 MeV for U, less than 1e-3 of E_B) is a fair C.
- Sim change since base: only the legend line was removed, and the test was changed to match. The legend is in the howto box.
