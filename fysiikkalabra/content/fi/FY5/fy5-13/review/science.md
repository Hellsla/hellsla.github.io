VERDICT: PASS
CONTENT-HASH: 2bf2f4310644d079

## Blocking

## Polish
- inquiry.json:108 — The feedback on the 150 Hz option in ennuste-2 runs in a circle: it says the frequencies are "kokonaislukukertoja, koska … joten … parittomia kertoja". — Say it once: the pipe must hold an odd number of quarter wavelengths, so 1,5 f1 is not an eigenfrequency.
- inquiry.json:122–123 (sim model/calc) — The pipe model holds the pressure (dU/dx) at the loudspeaker end fixed, not the displacement there (U(0) = a·cot kL open, a·tan kL closed). So off resonance, at 200 Hz and 400 Hz, the open end of the closed pipe shows S. Koe-2 asks the student to record exactly these frequencies. The model box already limits the open-end antinode to "ominaistaajuuksilla" (C). — You could add one clause: between the peaks the speaker end can show a node too, and the pattern is weak.
- inquiry.json:123 — The calc text gives "a = 1,0 mm" for all three cases. In the pipes, a is not the speaker's displacement amplitude. — Write "kielessä täryttäjän amplitudi a = 1,0 mm; putkessa a on mittakaavan vakio", or similar.

## Checked
- I recomputed every number in one script (my own formulas, compared with lesson-answers.py) and all agree: example v = 2Lf1 = 143 m/s, L' = v/(2f1') = 0,433 m. Error-spotting item: 200 → 100 Hz, λ1 = 3,4 m. Transfer task: 3v/(4L) = 170 Hz, f1 = 56,7 Hz; the mistake values 113 and 227 match their feedback. Check 2: λ3 = 4L/3 = 0,80 m (mistakes 0,40 and 2,4). Pysähdy items: 0,60 m and 300 Hz. Misconception: 2,40 m.
- I reproduced the sim's steady state. String (0,60 m, 120 m/s): A = 16,7 mm at 100, 200 and 300 Hz with 2, 3 and 4 nodes, and 1,0 mm at 50, 150 and 250 Hz. Closed pipe (0,85 m): 16,7 mm at 100, 300 and 500 Hz; 1,0 mm at 200 and 400 Hz; 1,41 mm at 150 Hz. At every peak there is a node at the closed end and an antinode at the open end. Open pipe: peaks at 200 and 400 Hz. Every number in the prediction feedback and the conclusion's model answer matches.
- sim.js uses the same complex functions as the calc text and the spec. The eigenfrequencies are not entered into the model; they come out of the denominators. A peak's height is 1/sinh(0,06). The speed control changes only the phase.
- Experiments: each locks tila and L (koe-1 also v), varies f, and reaches its initial values on the slider. simState gives A, solmut, kuvut and lambda.
- Formulas and their conditions: string and open pipe f_n = nv/(2L); closed pipe n odd. The ideal reflection and the end correction are stated. The energy and resonance mechanisms are right.
- Figures: the superposition animation is consistent (λ = 214 px moves in one period T, the sum scales by cos, 0,707 at T/8, nodes λ/2 apart, a node at the wall). The node, string and pipe diagrams match their conditions. The option figures match their option texts, and exactly one option is correct in kertaus, both predictions, the error-spotting item and check 1.
- Exit ticket, check 3 model answer and summary agree with the theory. Scope fits FY5 "seisovat aallot".
