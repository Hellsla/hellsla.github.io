VERDICT: FAIL
CONTENT-HASH: e3b0c44298fc1c14

## Blocking
- **[A, assessment] tasks.json fy9-lampo-s3 a, last criterion** "Jatkaa suoraa katkoviivana vaaka-akselille asti c-kohtaa varten" (1 p): part a asks only "Esitä … kuvaajana, ja sovita pisteisiin sopiva malli". A student who does exactly that loses a point. Extending the line is what c asks ("Määritä kuvaajasta…"), so move the point to c, or add "jatka suoraa vaaka-akselille asti" to the text of a. The same goes for the graph_axes detail "asteikot alkavat nollasta".
- **[A, assessment] tasks.json fy9-lampo-s5 c**: the task asks for "kolme parannusta" with reasons, but the rubric also awards a fourth item (`uncertainty`: repeat the measurement, 1 p). A full answer with three different improvements (ice at 0 °C and dried, mass by difference, a lid) scores 4/5. Either award points per justified improvement (any three, for example 3 × 1 p plus 2 p for linking each one to its error source) with the listed items as examples, or name repetition in the task.

## Polish
- s6 d criterion and model answer: in engine braking the energy goes "moottorin kitkassa … jäähdytysjärjestelmä luovuttaa sen ilmaan". A large part is pumping and compression work on the air that leaves with the exhaust. Suggest "moottorin kitka- ja pumppaushäviöissä; energia siirtyy jäähdytysnesteen ja pakokaasujen mukana ilmaan", and accept either.
- s1 c: the criterion "Laskee vaiheiden osuudet … %" should also accept a direct comparison of the phase heats (18,0 GJ vs 3,39 GJ). The claim concerns speed, so the criterion on times is fine.
- s2 a `assumptions` criterion and s4 c conclusion detail (sohjo): both say more than the part asks. Mark them as examples, not requirements.
- teacher.md "Tutki": "lukee käyrästä yhden vaiheen ajan ja lämpötilat". The melting-curve's horizontal axis is energy Q (kJ), not time.
- inquiry lt-6 feedback and masto use $L$, $L_0$, but the unit's formula uses $l$, $l_0$. Use one symbol throughout.
- `practice.py hash fy9-lampo` returns e3b0c44298fc1c14, the SHA-256 of empty input, so it hashes nothing for a unit. The unit hash is b31d9bc6f9461878 (`units.py hash`). The tool needs a look.

## Checked
- I recomputed every answer and every quoted intermediate value of s1–s8 in my own script, against answers.py. All agree: 21,9 GJ; 17,4 h; shares 82/16/2 %, 2,7 h and 14 h; 81,6 K; 1,67 kW; 35,8 %; s3 least-squares slope 0,1326 g/W, r 2,26 MJ/kg and intercept 69 W, and the read points give 2,256 MJ/kg and 69,9 W within the accepted 2,2–2,3 and 50–90 ranges, single-run value 2,54 (+13 %); 371 and 333 kJ/kg; 31,5, 133,7 K and 40,2 %; 0,222 K/s, 900 and 360 s; 53,9 and 20,1 kJ, 0,101 kg.
- The rubric points add up to each part's points in all 31 parts (s3 = 20 p, as teacher.md says).
- Unit and inquiry numbers: aineisto 2083 with its three mistakes, amme, juhlajaat, masto and katko with every mistake value, tarkistus-2/3, lt-1…lt-6 (exactly one correct option each), and the hook figure (21/355/774 kJ, to scale).
- Figures fy3-7/melting-curve ((0; −16), (20; 0), (220; 0), slope 4,18 kJ/(kg·K)) and fy3-6/heating-line ((0 s; 20 °C), (180 s; 60 °C)) match their solutions.
- Physics: conditions are stated for $Q = cm\Delta T$, phase changes at constant pressure, $\Delta U = Q + W$, expansion (about 100 K) and $P = UA\Delta T$. The ice–water boundary cases, the mug argument in s5 b, the 4 °C stratification and the snow insulation are correct, there is no "lämmöksi", and nothing goes beyond FY1–FY4.
