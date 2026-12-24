VERDICT: PASS
CONTENT-HASH: c4712c6533c4a5d3

## Blocking
None.

## Polish
- `inquiry.json:375` — a footbridge deck at 0.50 Hz "kun sillalla juostaan tahdissa": running steps come at about 2.5–3 Hz, so the cause does not match the frequency. The calculation is right — drop the running, or use a slow swaying of the bridge.
- The hook's detector takes 20 readings per second, while the simulated data have 10 points per second — use one rate if the hook is meant to describe the simulation's data.

## Checked
- Read: the whole packet (lesson.md, inquiry.json, answers script, exit ticket, sim-spec, sim.js, guardrails).
- Looked at: 12 figure captures and the simulation at 390 px. The exercise set was not judged.
- Data sets rebuilt from the generator in sim.js: d = 0.126, 3.705 and 1.849 cm for A = 6, 12 and 3 cm, as the feedback says (0.13; 3.70; 1.85).
- Best fit by a search over every A in 0.5 cm and T in 0.05 s steps: 6.0 cm and 1.60 s; 4.5 cm and 0.80 s; 8.5 cm and 2.20 s. Each is the only best one.
- By hand: example 2.0 cm; siirto 4.0 cm · sin 1.257 = 3.80 cm; tarkistus-2 0.556 Hz.
- Accepted bands: koe-3 2.134–2.266 s, siirto 3.724–3.876 cm, tarkistus-2 0.549–0.571 Hz. No listed mistake is inside; the sign error −3.8 is rejected.
- Figures: amplitude from the equilibrium level, period between like points, circle and sine curve at the same phase (figure 8), 3T = 3.6 s (figure 9).
- The data are called simulated throughout.
