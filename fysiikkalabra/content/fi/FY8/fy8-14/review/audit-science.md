VERDICT: PASS
CONTENT-HASH: 922c761c2ad28615

## Blocking

## Polish
- inquiry.json:371, 374 (tarkistus-3 model answer and criterion) — "annosnopeus pienenee etäisyyden neliön mukaan" holds for a small source seen from far; a patient is an extended source — write "likimain". (Minor, B)
- lesson.md:15 (figure rontgen, description) — "Luihin osuvat fotonit pysähtyvät, muut jatkavat" is all-or-nothing, while the text says 1,1 cm of bone passes half — write "suurin osa luihin osuvista fotoneista pysähtyy". (Minor, B)

## Checked
- Read every line of the packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Rebuilt the seeded PET model: N = 10, 20, 50, 200 give 4,1; 1,0; 1,0; 0 cm and 30, 20, 30, 32 %: as quoted.
- Recomputed the example: n_A 2,353, n_B 4,198, ratio 3,59, shares 0,1957 and 0,05449.
- Half-value table (30, 60, 100 keV), 20 cm shares, lead 0,26 and 3,9 mm: agree with the coefficients in lesson-answers.py; XCOM itself was not opened.
- Annihilation 8,187e-14 J, 511 keV, 1,24e20 Hz; siirto 772 MBq; all mistake values.
- Time-of-flight box 6,0 cm on the first detector's side; CT box 80 times; sterilisation 6 K; Tc-99m 6 % after a day.
- X-ray origin, contrast by atomic number and energy, coincidence, radiotherapy limits, justification and dose limits: right.
- Dose table and the Radiation Act were judged from my knowledge; the linked sources were not opened.
- Not done: no screenshots existed, no figure or simulation was looked at rendered; the image-based figures were judged from labels and descriptions.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — mechanisms, model limits and numbers are right.
- Dimension 6 (physics of the assessment): 5 — answers recompute, distractors wrong for the stated reasons.
