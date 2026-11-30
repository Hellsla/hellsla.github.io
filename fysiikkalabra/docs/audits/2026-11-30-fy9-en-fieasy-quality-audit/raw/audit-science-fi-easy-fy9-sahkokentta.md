VERDICT: PASS
CONTENT-HASH: d9905d1974ec269d

Audit (report only) of the fi-easy unit fy9-sahkokentta on current main: unit.json, unit.md, inquiry.json, exit-ticket.json, teacher.md, sovella/tasks.json, sovella/solutions.md, against the approved Finnish content/fi/units/fy9-sahkokentta/.

## Blocking
None.

## Polish
- [Minor, B, fi-easy-only] unit.json `key_concepts` "kapasitanssi": "Kertoo, kuinka paljon varausta kondensaattoriin mahtuu yhtä volttia kohti". "Mahtuu" suggests the capacitor is a container with a fill limit. The limit on its charge is set by breakdown (E_max), which the unit treats separately, and the capacitor stores ±Q on its plates, not a net charge. Fix: "Kertoo, kuinka suuri varaus kondensaattorin levyille siirtyy yhtä volttia kohti: $C = \tfrac{Q}{U}$."

## Checked
1. The fi-easy and Finnish versions compared by script. Every JSON non-string value (correct flags, answers, units, tolerances, points, mistake values) is identical, and every number and LaTeX formula in every JSON string matches field by field. unit.md, solutions.md and teacher.md also match section by section, with three exceptions, all worded differently but correct:
   - two kartta labels ("levyjen välillä sama kenttä", "piirrä ensin tilanne, katso sitten tunnusmerkki");
   - s7 Yleisiä virheitä no longer shows the "250 V : 5,0" division, but it keeps the 50 V/cm mistake;
   - one added "a" in Hyväksytään myös.

   The conditions survive: Coulomb for point charges or uniform spheres, U = Ed only between large parallel plates, the plate formula for small d with the dielectric filling the gap, constant Q when disconnected vs constant U when connected, η = P/(GA) at normal incidence, LED at a constant U_D in forward bias, and a small source resistance.
2. Field, potential and energy are kept apart in every simplified sentence. F = qE is the force, and a field line gives the direction of the force on a positive charge. The kenttä-voima confusion is corrected (oljypisara choice 4). In W = QU_AB, U_AB = V_A − V_B. A charge released from rest moves the way its potential energy decreases. The potential zero changes V but not ΔV, E or v (s7 d). Energy: ½QU is stored and the other half becomes internal energy; the energy lost in s2 d becomes kinetic and internal energy, and resistor power becomes internal energy. There is no "lämmöksi". The safety causality is correct: the danger is a potential difference driving current (bird, step voltage, cow), the RCD compares phase and neutral current, and the fuse protects the wire.
3. One Python run recomputed 49 values with my own formulas, including all inquiry and exit-ticket answers and s1–s8. Examples: s1 0,493 mN, 18,7 nC, 0,247 mN, 6,35 cm (exact too); s2 184 pF, 0,830 µC, 1,87 mJ, 804 V, 0,334 mJ; s3 ε0 8,84·10⁻¹² F/m, b 22 pF; s4 1,5 mV, 11,5 kV, 4 mm; s5 0,989 W, 16,5 %, 21,35 %; s6 40,2 km/s, 87,5 mN, 349 m/s, 5,64 kg, 1,76 kW, about 76 kg chemical; s7 5,0 kV/m, 2,41·10¹¹ m/s², 98 km/s, −50 V; s8 17,3 mA, 66 mW, 63 %, 127 Ω → 130 Ω, 440/110 Ω; the teacher's 0,71 mm. All agree, including the distractor values.
4. There is one correct option per choice, and every distractor's feedback is right. Rubric criteria add up to each part (7 × 15 + 20 = 125, as teacher.md says).

## Scores
physics and mathematical correctness 5 · experimental reasoning and data analysis (models, uncertainty) 5
