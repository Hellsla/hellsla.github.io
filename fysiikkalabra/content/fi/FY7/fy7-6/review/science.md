VERDICT: PASS
CONTENT-HASH: 75b1373a10e13ad0

## Blocking

## Polish
- inquiry.json:151 and 197 — the table (three significant digits) shows Q = 196 mJ for copper and aluminium, but the model answer quotes $196.0$ and $173.9$ and compares with $196.2\,\text{mJ}$ — add `"decimals": 1` to `lampo` in both experiments, as in fy7-4.
- lesson.md:233 — "teho, jolla liike-energia muuttuu sisäenergiaksi" follows the steady fall, where potential energy is converted — "teho, jolla mekaaninen energia muuttuu sisäenergiaksi" (C).
- Figure induktio — $\overline{B}_\text{ind}$ is violet like the current and $\overline{B}$ grey; the other figures draw the field green — green if redrawn (approved by the teacher).

## Checked
- Own integration of ma = mg − kv: 0.45, 4.24, 6.68, 0.82 s; 4.43, 0.24, 0.15, 1.49 m/s; Q 0, 195.6, 196.0, 173.9 mJ (plastic, aluminium, copper, slit); simState, feedback and model answer agree.
- Worked example 0.29402 J, 0.1 %, 0.003 K; pause task 0.059 W; roller coaster 21 kN (mistakes 25, 9, 42), 8.8 m/s²; check 2 42.4 mW (4.32, 0.518).
- Simulation run in the browser: `pending` names the three measured keys until the fall ends and is then empty; finished values right for four tubes and the steel piece; a changed tube makes them pending again. Physics unchanged.
- This branch's recording button does not read `pending` yet (templates/inquiry.js): the shared change 0a268700e6 must be merged; until then a row of zeros can be recorded, as before.
- Ring and tube figures (rendered): currents, $\overline{B}_\text{ind}$, poles and forces follow the right-hand rule and Lenz's law; $\overline{G}$ and $\overline{F}_\text{j}$ equal at steady speed.
- Rod on rails (rendered): flux in and growing, induced field out, current anticlockwise, force left; text agrees.
- Core figure: loops inside the laminations; energy bars to scale.
- One correct option each, distractor feedback right; experiments vary only the tube.
- Energy argument, eddy currents, applications and exit ticket: mechanisms and conditions right; model limits stated.
- Hash identical at the start and the end.
