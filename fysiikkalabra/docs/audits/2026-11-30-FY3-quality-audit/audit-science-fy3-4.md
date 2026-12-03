VERDICT: PASS
CONTENT-HASH: 4957ba77ce7242ed
Mode: audit (full)

## Blocking

## Polish
- inquiry.json:58, 67 (pred-1, wrong options) — Minor, consistency: the feedback says "Mittauksesi näyttävät …", but these values come from the simulation. The correct option's feedback and the conclusion call them "Mallin arvot", as the brief asks. — Fix: write "Mallin arvot näyttävät …" in both.
- inquiry.json:181 (exp-1 solution, Vastaus) — Minor, rounding reason: it gives two significant figures "koska syvyysero 5,0 m tunnetaan kahden numeron tarkkuudella". The depths are slider settings, so they are exact, and the readouts have 0,1 kPa resolution. The real limit is the 0,1 kPa readout over a 49 kPa difference, which allows three figures (9,80 kPa/m). — Fix: give the answer as 9,80 kPa/m with that reason, or justify two figures by the readout's resolution.
- lesson.md:31 ("Nesteen paine syntyy nesteen omasta painosta") — Minor, C/B border: the sentence leaves out the surface pressure p₀ that the liquid also carries. The section "Ilmanpaine ja ylipaine" adds it two paragraphs later, so the student is not left with a wrong picture. — Fix: write "Nesteen hydrostaattinen paine syntyy …".
- lessons/FY3/fy3-4/lesson-answers.py — Minor, coverage: it computes only the retrieval task. The worked example, pred-1/pred-2 values, siirto, check-2, check-3, the exit ticket and the 30 m dam value are not computed. They are all correct (recomputed below). — Fix: add them, as the house rule asks for every lesson and inquiry number.

## Checked
- Recomputed every lesson and inquiry number in one script, and all are correct: 60 N / 2,0 cm² = 300 kPa; dam 30 m 294 kPa ≈ 290 kPa; example ρgh 117,72 kPa, p 218,7 kPa ≈ 219 kPa, F 1765,8 N ≈ 1,77 kN (≈ 180 kg); exp-1 49,05/98,1 kPa, 150,05/199,1 kPa; pred-2 121,6 kPa, 222,6 kPa, +11,8 %; siirto 0,757 m (mistakes 10,3 m and 7,57·10⁻⁴ m); check-2 891,9 → 890 kg/m³ (mistakes 2179 and 0,892); check-3 29,4 kPa and 1,77 N; virhe 29 kPa; retrieval 29 430 N and 305,8 N.
- p = F/A and p = p₀ + ρgh are stated with their conditions: a liquid at rest, constant density, compressibility ignored (sim model box). The scope fits FY3; buoyancy is only named in a distractor's feedback.
- The pressure–depth figure is to scale: 101 kPa sits at y 194,1 against the drawn 194,5, and 199 kPa at y 105,9 against 106,5. The brick figure shows A₂ = 3A₁ with equal force arrows.
- In sim.js, p = 101 + ρg·h/1000 matches the lesson. The readout shows 49,1 kPa and 150,1 kPa at 5 m, which matches the exp-1 solution (screenshot exp-exp-1-390-1). Both experiments set h and ρ and lock the other one. The simState keys pOver and pTotal exist.
- Every choice item has exactly one correct option, and every distractor's feedback says why it is wrong.
- Pressure acts equally in all directions, and the force is normal to the surface. On the dam and the window, only the overpressure loads them; this agrees across theory, summary, checks and exit ticket.
- check-3's model answer and criteria ask only for what the task gives.

## Scores
- 1 Physics and mathematical correctness: 4. Every number recomputes and nothing is taught wrong. There are small imprecisions: a rounding reason, the "Mittauksesi" wording, and the source of liquid pressure.
- 6 Experimental reasoning (physics): 4. The variables are isolated and locked, and the values are called model values in the model answer. The rounding reason in exp-1 is thin.

Findings: Critical 0, Major 0, Minor 4.
