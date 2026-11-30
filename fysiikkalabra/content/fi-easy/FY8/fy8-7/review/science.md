VERDICT: PASS
CONTENT-HASH: fe42f4bd4bdd96ab

## Blocking

## Polish
- inquiry.json siirto prompt — "Kuinka paljon lämpöä kuituun syntyy sekunnissa" makes heat sound like something produced in the fibre (guardrail: heat is energy in transfer). The physics is right, because the prompt already says the energy difference stays as internal energy. A tighter wording: "Kuinka suuri lämpöteho kuidusta on vähintään siirrettävä pois?"
- lesson.md "Kvanttirakenteiden sovelluksia" / Tunneloituminen — saying flash memory is written "by tunnelling" holds for NAND (Fowler–Nordheim). NOR cells are programmed by hot-carrier injection. This is fine at this level (C); "esimerkiksi" would make it fully exact.

## Checked
- Round-1 fix: siirto 1000 W·(1070/976 − 1) = 96,31 W, rounded up to 97 W because it is an at-least value. Two significant figures, as in 1,0 kW. A tolerance of 2 % keeps 96 W inside. The mistakes 87,9 W and 1096 W are right, and so is hint 3 (1096,3 W). The solution is symbolic first, and its check (1,27 eV against 1,16 eV) is right.
- One script recomputed every number in lesson-answers.py with my own formulas, and all of them agree: worked example 3,18·10^15 1/s and 633 nm, pysähdys 1,91 eV / 1,9 keV and 2,76 eV / 1,0 eV, misconception 1,91 and 3,06 eV, kertaus 1,96 eV, virhe 1,34·10^16 against 1,3·10^25 (≈5 MW), tarkistus-2 532 nm (mistakes 397 and 228 nm), quantum-dot energies 2,58–2,00 eV, bulk CdSe 713 nm, ruby lifetime ratio 3·10^5.
- Rate equations in the sim: the three-level medium gives n2 = Wτ/(1+Wτ), clamped at 55 % at the threshold 1,22 W, with P_out 12,5 / 35 / 80 / 125 / 170 mW. The two-level medium gives Wτ/(1+2Wτ): 33,3 / 40,0 / 45,5 %. Without the mirrors there is inversion (66,7 / 83,3 %) and no beam. The sim.js code matches lesson-answers.py, sim-spec and the model and calc boxes.
- The experiments lock levels and mirrors and vary P. The simState keys n2, inv and Pout exist. The koe-1 capture shows the initial state set correctly (N2 = 50 %, no beam at 1,0 W).
- Predictions: each has exactly one correct option, and every distractor's feedback quotes the right model values. The johtopäätös model answer matches them (N2 ≤ 50 % at 1,0 W or less).
- Theory: stimulated emission, why a two-level medium cannot exceed 50 % (equal rates of excitation and stimulated emission), the thermal-equilibrium statement, the threshold, and the semiconductor laser's bands stated separately. The causality is sound.
- Rate graph drawn to scale: the points (405, 2,04), (532, 2,68) and (650, 3,27) and the line through the origin agree with the axes within 1 px. The quantum-dot radii are proportional to d.
- tarkistus-1 and kvanttipisteet: one correct option each. The "kääntäen verrannollinen" distractor is properly refuted (×3 in d, only 2,58 → 2,00 eV).
- Facts: the 2023 chemistry Nobel (quantum dots), the 2025 physics Nobel (macroscopic tunnelling and energy quantisation in circuits), ruby 694 nm, He–Ne 633 nm, cleaved facets as mirrors.
- Scope: within FY8 "laser ja kvanttirakenteet"; tunnelling is optional, as the täsmennys allows.
