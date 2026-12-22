VERDICT: PASS
CONTENT-HASH: b65b3de4d420a42f

## Blocking

## Polish
- lesson.md:384 — "In the spectrum of an instrument the peaks are at the frequencies of the harmonic series" holds for strings and open tubes only; a closed pipe has mainly odd harmonics, so its peaks are spaced $2f_1$ apart. — Add "a string or open-tube instrument", or "usually".
- lesson.md:468 — The conditions name only the source's speed; a listener moving away also needs $v_\text{H} < v$. — Write "the speeds are less than the speed of sound".
- inquiry.json `simulaatio.model` — "slowed down by about 400" is true only at *normal* (*slow* gives 800, *fast* 200). Taste only.

## Checked
- One script recomputed every number of the inquiry and the lesson with my own formulas; all match lesson-answers.py. Covered: experiments, predictions, worked example (341.10, 285.78, 55.32 Hz), find the error (659 Hz), transfer (2076.8 Hz; all its mistake values lie outside the tolerance), check 2 (342.9 m/s), retrieval, λ range, exit ticket.
- sim.js: I derived the arrival-time geometry myself. The Doppler formula is never used, and the wavelength is $|v \mp v_\text{L}|T_0$. In Playwright, `simState` at u = 0, 34, 102 and 150 m/s equals the formulas in both situations. The measured keys are present, and the restart comes before the source and a listener meet.
- Experiments: situation and f₀ are locked, only u varies, and the required speeds are reachable.
- Every choice item has exactly one correct option, and every distractor's feedback gives the right mechanism (wavelength versus meeting rate, speed relative to the air).
- Figures: compressions lie at the pressure peaks; the positions on the log scale are right; the spectrum bars sit at 220·n Hz; the beat figure has 12 and 14 cycles, so two beats; the beat task's loud moments are 0.25 s apart; the spectrum task's strongest peak is 400 Hz; the Doppler picture is correct.
- The conditions (air at rest, motion along the line, speeds below v) are stated in the theory, the sim boxes and the worked example. The roadside versus on-line distinction is consistent everywhere.
- Scope fits the slot, with the Doppler formulas as optional further information. Solutions are symbolic first, with justified rounding. The FFT resolution and the sampling statement are correct.
