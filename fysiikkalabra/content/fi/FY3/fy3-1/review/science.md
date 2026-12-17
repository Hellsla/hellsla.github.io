VERDICT: PASS
CONTENT-HASH: aa80cdc6b5a12202

## Blocking

## Polish
- lessons/FY3/fy3-1/lesson-answers.py — computes only the three retrieval numbers; the worked example (1177,2 N, 445,2 N), siirto (72,67 N), check-2 (8,8 m/s²), kalibrointi (3,5 N), the pred feedback values (98,1/294/196/248 N) and the exit ticket (7,5 cm) are not computed there, though all are right — add them so the inquiry's numbers have a computed source.
- lesson.md:206 — the MAFY formula name says "Maan pinnalla" while the section applies G = mg on the Moon, Mars and Jupiter; the following sentence ("Muualla g on erilainen") covers it, so C, but a reader may stumble.
- lessons/FY3/fy3-1/sim.js:833 — with the fixed 2480 N full scale, the default 10 kg on Earth stretches the spring only about 7,5 px and on the Moon about 1,2 px (arrow 4 px / 1 px); the hook's "jousi venyy paljon vähemmän Kuussa" is hard to see at the default mass. Physics is right; consider pointing exp-2 to a larger mass or noting the ruler reading.

## Checked
- Recomputed in one script every number: pysähdy (9,0 cm), retrieval and its three distractors, pred-1/pred-2 feedback, kalibrointi (3,5 N; 5,6·1,6 ≈ 9,0), worked example and Mars/Maa ≈ 0,38, 70 kg ≈ 690 N, siirto 72,67 N and its mistakes (19,44; 117,72; 7,41), check-2 8,8 and mistakes (0,114; 44,9), check-c2 ≈ 15 N, exit ticket 7,5 cm, Kuu/Maa ≈ 0,17: all agree.
- Figure force-extension: points (2,5; 1,0), (5,0; 2,0), (10; 4,0) on the line through the origin, slope 0,4 cm/N, to scale as claimed.
- Figure weight-mass: Maa 981 N, Mars 371 N, Kuu 162 N at 100 kg and the Jupiter slope 24,8 m/s² match the pixel scale.
- Scene picture: Moon spring near rest length, extension plausibly one sixth of Earth's.
- sim.js: G = m·g with the lesson's table values; stretch, arrow, ruler and pointer share one proportional scale; bars proportional to m·g; simState exposes m, body, g, G for exp-1 and exp-2; readout shows model values.
- Experiments isolate the varied parameter (body locked in exp-1, m locked in exp-2); conclusion model answer calls sim numbers model values.
- Exactly one correct option in every choice item; each distractor's feedback names the real error (no "surface to press against", no air-pressure weight, no cold-stiffened spring).
- Definitions (voima, paino, massa, newton, g) agree with the glossary; weight as an interaction measure, mass invariant; bathroom-scale and ISS caption correct.
- Scope: no Newton's laws, vectors or F = ma; 1 N = 1 kg·m/s² deferred to FY4.
- Significant figures: example three figures, siirto two (12 N), check-2 two.
