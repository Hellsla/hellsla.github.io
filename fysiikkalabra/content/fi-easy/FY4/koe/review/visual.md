VERDICT: FAIL
CONTENT-HASH: 5b4396256a89fa1d

## Blocking
- [Major] "Kokeen osat" box (lang/fi-easy.json, exam "max" string) — "mutta kaikki tehtävät eivät lasketa" is ungrammatical — a plain error in the exam's key instruction, on a page meant for readers who need easy Finnish — write "Kaikkia tehtäviä ei lasketa mukaan." as its own sentence (shared file: check the other courses' easy exams too).

## Polish
- [Minor] k4 a first tick at 390 px: "(" ends a line and the formula starts the next — drop the brackets.
- [Minor] rubric and model answers: ranges such as "75–77 m" and "0–8 s" may break at the dash — keep each in one LaTeX span.
- [Minor] k7 b first tick: hint "Δt = 9,0 ms." repeats the tick — drop it.
- [Minor] k1 e figure D: label N touches its arrow — move the label clear.
- [Minor] stacked unit fractions in the Sijoitus rows are very small at 390 px — write the unit once on the result.

## Checked
- Full reading of the whole page (not a delta), own Playwright captures of preview/ (not screenshot.py): 390 px top to bottom, every box open, multiple choice committed where present.
- All seven figures also enlarged.
- 1280 px: whole page at reduced scale, for layout only (not proofread there). No .katex-error, page width equals viewport, no script errors.

## Scores
illustrations 5 · typography 4 · Finnish 4 · accessibility 5
