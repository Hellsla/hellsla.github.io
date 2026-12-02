VERDICT: PASS
CONTENT-HASH: 41a5dc8b772277dd

## Blocking

## Polish
- inquiry.json:356 — "Lämpöenergia on yhtä suuri kuin auton alkuperäinen liike-energia" says the brakes' whole thermal energy equals the kinetic energy, but only the *increase* does (and a little goes to sound and the air) — "Lämpöenergian kasvu on yhtä suuri kuin …".
- lesson.md:150 — "Kysytään sitä mekaanista energiaa $E_\text{lämpö}$" gives a thermal-energy symbol to "mekaanista energiaa". It reads as the mechanical energy that was converted, but it mixes the two names — "Kysytään energiaa $E_\text{lämpö}$, jonka kitka muuttaa mekaanisesta energiasta lämpöenergiaksi".
- lesson.md:14 (caption) — "Veden potentiaalienergia muuttuu turbiinissa liike-energiaksi": the water gains its kinetic energy as it falls in the penstock, before the turbine, and the turbine then turns that into the rotor's kinetic energy. This is a fair simplification at this level (C); it could be worded "muuttuu liike-energiaksi, joka pyörittää turbiinia".
- assets/sims/fy2/fy2-1/sim.js:1000 — the note says "joulina"; it should say "jouleina" (spelling only).

## Checked
- I recomputed every simulation value with my own constant-friction integrator in arc length. Experiment 1 (t = 1, 2, 3 s): E_p 63/862/424 J and E_k 918/119/557 J. Experiment 2 (t = 0, 8, 16 s): mechanical energy 981/469/143 J and thermal energy 0/512/838 J. The total is 981 J = mgh0 every time, so lesson-answers.py, the model answer and the feedback all agree with my values.
- sim.js: I derived the equation of motion of a bead on y = Ax²/2 myself. Friction is μmg·√(1+h'²) along the track, E_lämpö is μmg times the path length, and the stick rule |sin θ| ≤ μ is right. The model box states the constant-force friction and that air resistance is ignored.
- simState gives Ep, Ek, Eth and Ekok as whole joules that add up to the total. The adapter's t, h0 and kitka match the experiments' initial and locked values. Each experiment varies only t, and the capture shows 981 J at the start of experiment 2.
- Worked example: 840 J − 720 J = 120 J, solved symbolically first, kJ converted to J, rounded to tens of joules for a stated reason, and checked.
- Inquiry numbers: data 0,29 J (per bounce 0,12/0,10/0,07 J, about 20 % each), transfer task 335 kJ (ratio 3,9 to the potential energy), check-2 2380 J (5 % light; 2,4·10³ J falls inside the 2 % tolerance), exit ticket 3,8 kJ. All mistake values are the errors they describe.
- Figure "sailyminen": the bars are to scale at 0,16 px/J (300/450/50 and 700/100 J, each stack 800 J), and the skateboarder's heights match E_p.
- Predictions, experiment questions, virhe, check-1 and check-kitka: each has exactly one correct option, and every distractor's feedback gives the right reason.
- Definitions: heat is energy in transfer, with net transfer from warmer to colder. The lesson uses "lämpöenergia" (allowed in FY2). Friction converts energy and does not create it. The isolated system is stated wherever the conservation law is used.
- Scope: no expressions for E_k or E_p, no W = Fs, no first law. The lesson stays within FY2's energy forms and conservation.
- Content hash was the same at the start and at the end.
