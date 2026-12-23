VERDICT: PASS
CONTENT-HASH: c9b8b613e21a624c

## Blocking

## Polish
- inquiry.json:371, 374 (tarkistus-3) — the dose rate is said to fall with the square of the distance; that holds for a small source, and a patient near the nurse is an extended one — add "likimain". (Minor, B)
- lesson.md:19 (figure rontgen, description) — "Luihin osuvat fotonit pysähtyvät. Muut fotonit kulkevat kudoksen läpi" is all-or-nothing, while the theory gives half-value thicknesses for both — "Luu pysäyttää suuremman osan fotoneista kuin pehmytkudos". (Minor, B)

## Checked
- Read every line of the fi-easy packet: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails.
- Rebuilt the seeded PET model: N = 10, 20, 50, 200 give 4,1; 1,0; 1,0; 0 cm and 30, 20, 30, 32 %, as quoted here.
- Recomputed the half-value table, 20 cm shares, example 3,59, CT box 80, time-of-flight box 6,0 cm, siirto 772 MBq and its mistakes, 511 keV, 1,24e20 Hz.
- Recomputed Tc-99m 6 %, Am-241 2 %, sterilisation 6 K, lead 0,26 and 3,9 mm (ratio 15).
- Attenuation figure: halves at 3,4 and 1,1 cm, bone quarter at 2,2 cm.
- X-ray origin, photoelectric contrast, annihilation, coincidence and time of flight, multi-beam therapy: mechanisms right, limits said.
- The sim matches sim-spec.md and lesson-answers.py; its simplifications are stated.
- Dose values, STUK/ICRP sources and the Radiation Act were judged from knowledge; no source was opened.
- Not done: no screenshots existed; no figure or simulation was looked at rendered.
- Not judged: exercises, answers.py.

## Scores
- Dimension 1 (scientific accuracy): 5 — models, mechanisms and numbers are right.
- Dimension 6 (physics of the assessment): 5 — one right option each, feedback and values correct.
