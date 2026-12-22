VERDICT: PASS
CONTENT-HASH: a0058f56b15383aa

## Blocking

## Polish
- inquiry.json:110 (`calc`) — the new readings current and stopping voltage are not explained: neither $U_\text{s} = E_\text{k,max}/e$ nor the current's rule (20 nA at 100 % intensity, falling linearly to zero at $U_\text{s}$) is given.
- inquiry.json:118, 166, 214 (`initial`) — no `U`, so a retarding voltage left on stays on: with 2 V set, "Aseta alkutila" of koe 2 keeps U = 2 V and the picture shows electrons turning back. The measured E, E_k,max and n are unaffected — add `"U": 0`.
- tests/sims/fy8-1.json — no assertion covers `current` or `Us` — add e.g. 405 nm, 50 %, U = 0,35 V: 5,01 nA, U_s = 0,70 V.
- lesson.md, Tiivistelmä, 4th bullet — "intensiteetti määrää irtoavien elektronien määrän" holds for one colour above the threshold; as the theory says — add "samanvärisellä valolla, kun $hf \geq W$".
- lesson.md, third pysähdy — 0,6 → 3,6 eV is exactly sixfold; "yli viisinkertaiseksi" is true but loose — "kuusinkertaiseksi".

## Checked
- Recomputed in one script with own formulas: hc = 1240 eV nm; 500 nm 2,48 eV; λ0 Na 525,4 and Zn 285,7 nm; example 0,702 eV; wave-model time 6,9·10^3 s = 1,9 h; siirto 652,6 nm; tarkistus-2 2,756 eV; exit 6,6·10^-19 J, 2,10 and 2,64 eV. All agree.
- Mistake values (5,71·10^14, 4,59·10^14, 1,05·10^-16, 4,41·10^-19) match the errors their feedback names.
- Simulation run in the browser at 13 settings: E, E_k,max, n, I and U_s equal my values; Na emits at 525, not 530 nm; Zn at 285, not 290 nm.
- Retarding voltage: I = I_sat(1 − eU/E_k,max) follows from the stated even energy spread. My re-run of the picture's motion code: none arrive at U_s, 39–40 % at half of it (reading 50 %; 13 % leave sideways even at U = 0).
- Experiments vary one parameter, lock the other two that affect the measured keys, and give the numbers quoted in feedback and model answers.
- Every choice item has exactly one correct option; the distractors' feedback is right.
- Graph: coordinates give f0 5,71 and 10,5·10^14 Hz, 4,26 and 2,28 eV at 16·10^14 Hz, parallel lines. Energy figure's proportions fit 1,91, 2,36 and 3,06 eV.
- Hero and zinc figures show the right outcomes.
- Conditions stated: hf ≥ W, one photon per electron in ordinary light, vacuum wavelength. Scope within FY8; UV-C safety right.
- Hash unchanged at the end.
