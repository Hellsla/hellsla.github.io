VERDICT: PASS
CONTENT-HASH: fd97737f09616895

## Blocking

## Polish
- lesson.md:187 — "on aina yhtä monta moolia kaasua" is true only in the ideal-gas range; the next bullet gives the limit, but the word "aina" makes it sound universal — write "ideaalikaasulla" or "tavallisissa oloissa" instead of "aina" (it is only a polish item because the limit is stated right after).
- lesson.md:51 — "Siksi ... ja kelvinlämpötila on suoraan verrannollinen hiukkasten keskimääräiseen liike-energiaan" reads as though T ∝ ⟨E_k⟩ follows from neglecting the interactions — drop the causal link for the second clause and add "etenemisliikkeen" (guardrail: temperature measures the mean kinetic energy of motion from place to place).
- inquiry.json:422 (siirto, Järkevyys) — "tämä ero kantaa pallon, korin ja matkustajat" is a buoyancy argument, and buoyancy is FY4 (fy4-17) under the scope note — end the check at the mass difference, or mark it as a look ahead.
- sim.js draw — while the measurement is settling, the bar still shows the partial average (about 0,87 at 0,3 s in the 1280 px capture), but its number is hidden — hide the bar or grey it out while settling so that a student does not read a value off it.

## Checked
- I recomputed every number in one script: core-idea weighing m/M (0,2075/0,2064/0,2076/0,2068 mol, spread 0,56 %), R from the mean 8,318 and from He 8,302, the mistakes 4,82/3,32/121,7/8302/0,008302, the example (0,2073 mol, 0,829 g, 24,1 l/mol, air 6,01 g, speed ratio 2,69), the error-spotting item 1,215 → 0,0829, the transfer task 91 200 mol → 2645 kg (mistakes 9869 and 2,64; 1,20 kg/m³, 3367 kg, 722 kg), check-c2 1,068, check-2 3,0 (2,25 and 1,69), Boyle 150 kPa, the exit ticket 0,601 mol. All agree.
- The values in the "taulukko" table follow pV/(NT) = 1,05/1,00/0,98/0,98/0,99 from p/p_ref, and the predictions are 1, 2, 4, 1 and 5,14.
- I ported the simulation to Python (same PRNG, steps and impulse accounting) and ran it. The 2 s averages lie within about ±5 % of (N/100)(T/300)(100/V) in all five table states; the first state ends at 1,046 after 20 s, matching 1,05. At N = 20 the spread is ±11 % (sd 5 %), which matches the "noin ±10 %" box.
- The sim's physics is right: the 2D Maxwell distribution with ⟨vx²⟩ = ⟨vy²⟩ = kT/m, impulse 2m|v⊥| per unit perimeter, P_REF from pA = NkT, v ∝ √T. Its limits are stated: a 2D model, no particle collisions, and moving the wall keeps T.
- exp-1 and exp-2 lock T and V and vary only N. simState holds pMeasured and hitRate. N = 50 can be set with the slider (step 10).
- The predictions pred-n, pred-1, punnitus-vertailu, taulukko, check-1, check-c2 and virhe each have exactly one correct option, and every distractor's feedback is right.
- The model conditions are stated: R holds at moderate pressure and temperature, T in kelvins, absolute pressure, and the model fails at high pressure and low temperature.
- The units of pV are right (Pa·m³ = J, kPa·l = J). The rounding reasons in the example and the solutions name the limiting value correctly.
- The figures' numbers (n = 0,21 mol, 0,83 g and 6,0 g, 2,7 : 1, 1 mol masses, 2p cases) match the theory.
- The model answers for johtopaatos and check-3 agree with the theory and keep the model values and the example data apart.
