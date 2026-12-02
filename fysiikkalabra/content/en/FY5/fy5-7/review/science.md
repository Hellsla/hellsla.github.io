VERDICT: PASS
CONTENT-HASH: d86df99aa21effdb

## Blocking

## Polish
- inquiry.json `simulaatio` howto — "the weight moves as in the measurement": in sim.js the weight follows the noiseless data-set sine `xTrue`, not the noisy points (the readout shows the nearest point separately) — say "moves as the oscillation the data set was simulated from".
- inquiry.json `hook` — the motion sensor samples "twenty times a second", but the simulated measurement the student then fits has ten points per second — harmless (the hook is a real lab), but matching numbers avoid a question.
- inquiry.json `tarkistus-2` solution, Reasonableness — "a pendulum about 0.8 m long swings at this pace" relies on the pendulum period, which comes later in the course; L = gT²/(4π²) = 0.81 m is correct, so this is only an ordering remark. A forward reference or a plain magnitude check would do.

## Checked
- One script recomputed every number from the task data with my own formulas: worked example x = 4.0 cm·sin(5π/6) = 2.0 cm (degree-mode 0.18 cm); siirto 3.804 cm, distractors 0.0877 (degrees), −3.80 (f used as T), 8.0 (2A); kertaus 2.0; virhe T = 0.90 s, f = 1.1 Hz; tarkistus-1 A = 0.80 m, T = 3.0 s; tarkistus-2 3/5.4 = 0.556 Hz, distractors 1.8, 1.11, 0.185; tarkistus-3 T = 0.800 s, f = 1.25 Hz, range 0.378–0.482 m; exit ticket 2.0 Hz. All agree with lesson-answers.py and the text.
- Sim data regenerated independently (Park–Miller, ±0.25 cm, max |e| = 0.2500): d(A = 3, 6, 12; T = 1.60) = 1.85, 0.13, 3.70 cm; N = 6 and 3, f = 1.25 and 0.625 Hz; the grid best fit of set 3 is A = 8.5 cm, T = 2.20 s, d = 0.127 cm (reachable on both sliders). The best fits of sets 1 and 2 recover their own A and T.
- Experiments: koe-1 locks the data set and T and varies only A; koe-2 locks A; koe-3 frees both, as its task needs. Every measured key (d, N, f, A) is in simState.
- Predictions: exactly one correct option in each choice item, and every distractor's feedback is right; vaihe C = π/2 correctly means an extreme position at t = 0.
- Figures "to scale": kuvaaja T = 0.8 s, A = 4 cm (peaks at 0.2/1.0 s, upward crossings at 0.8/1.6 s); sovitus T = 1.2 s, A = 3.0 cm; tarkistus figure 3 cycles in 5.4 s, A = 5 cm. Osat: arrows A match the extremes, the pendulum angle is 21° with the string length kept. The ympyra animation is anticlockwise and its marker phase matches the radius.
- Model conditions stated: sine only for a spring or a small-angle pendulum, undamped, timing from an upward pass, radians.
- Scope: no ω or angular quantities beyond the sine argument in radians; within FY5 "jaksollinen liike, jaksonaika, taajuus ja amplitudi".
- Definitions (period, frequency, amplitude, equilibrium, phase) agree with the glossary and are used the same way throughout.
- GA Pro model A sin(Bt + C) + D interpreted correctly, including the sensor-distance sign in tarkistus-3.
- The fit wording follows the guardrail ("do not usually lie exactly"); the sim's numbers are called model values.
