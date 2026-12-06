VERDICT: PASS
CONTENT-HASH: 443e0741c3643cad

## Blocking

## Polish
- inquiry.json:122 (pred-3, the curved-track distractor) — "Pidempi rinne on myös loivempi, joten kiihtyvyys on pienempi" is true only on average: at $h_1 = 10\,\text{m}$ the arc starts at about 58°, steeper than the 45° ramp, and the student can see this in the sim. The conclusion (same speed) is right — write "keskimäärin loivempi" or "pienempi keskimääräinen kiihtyvyys".
- inquiry.json:59 (pred-1, the correct option's feedback) — "Sen liikuttamiseen tarvitaan myös kaksinkertainen liike-energia" is loosely worded — use "Saman nopeuden saavuttamiseen tarvitaan…".
- lesson.md:87 — "Vaunun nopeus … riippuu vain siitä, kuinka paljon alemmas vaunu on laskeutunut lähtökohdasta" also depends on the starting speed. In context the car starts from rest, so this is C. Optionally add "kun se lähtee levosta".

## Checked
- I recomputed everything in one script with my own formulas: sim model values (vpohja 14,0 m/s for 400 and 800 kg and on both tracks; h2 10,0 m with no resistance; at 200 N s 45,9 m, h2 7,66 m and ΔE_mek −9,19 kJ, which an analytic energy root-solve confirms; 100 N −4,74 kJ; 39,2 → 30,1 kJ). Also the worked example (924,16 J, 1569,6 J, −645 J → −6,5·10² J, 9,90 m/s, 41 %, 27 N < 314 N), the cart (36 J, 6,0 m/s), Etsi virhe (73,6/43,6 J, 4,2, 6,4 and 5,4 m/s), siirto 4,85 m/s with its three mistakes and 17 km/h, and check-2 14,7 m/s with its mistakes and 53 km/h. All agree with lesson-answers.py and the texts.
- sim.js: a = −g·dy/du − F/m along the track, RK4. The car moves only forward until its first stop, so W = −F s is right. E_p and E_k come from the state, so ΔE_mek = W is a result, not an input. simState gives vpohja, h2, s and dEm. The arc's slope is continuous at the floor, and the kink of the straight ramp is stated in the model box.
- Experiments: each one locks every parameter except the varied one and starts from the stated initial values.
- Every prediction, the exp-2 question, Etsi virhe and check-1 each have exactly one correct option. The distractor feedback names the misconception correctly.
- Derivation of the work–energy relation (ΣF Δx = ΔE_k): conditions stated (constant net force, along one axis), and the distance-versus-displacement caveat is correct. The energy principle W_G = −ΔE_p and the sign conventions for friction (stationary surface and air) are correct.
- Figures: "palkit" is to scale as claimed (160 − 64 = 96 px). In "laakso", point 2 is at half height and the ratio of the velocity arrows (41/58 ≈ 0,71) matches √½. In "tyo", F, F_μ and N have the right directions and signs of work.
- Energy goes to internal energy and is never called "lämmöksi". Liukukitka terms are not needed here. Conservative/non-conservative is stated consistently with the glossary.
- The model answers for the conclusion and check-3, the "Vastaus alun kysymykseen" section and the exit ticket agree with the theory. The hook's condition (no later energy input, a traditional chain-lift coaster) is stated.
- Scope: the lesson stays within FY4's central content (conservation of mechanical energy and the work–energy principle).
