VERDICT: PASS
CONTENT-HASH: 9054ba69aea437c8

## Blocking
(none)

## Polish
1. lesson.md "Mitä mittari mittaa" (about 150 words, over the 120-word rule) — äänenpainetaso, p0 = 20 µPa and the A-weighting caveat are beyond the slot goals (intensiteetti, taso, kuulokynnys, logaritmiyhtälö), and the A-weighting point is repeated in the paragraph after Desibeliasteikko, in the photo caption and in the Tiivistelmä — keep one short statement ("mittari mittaa painetta; tässä luvussa lukemaa käsitellään intensiteettitasona") and move the rest to the noise chapter. Minor.
2. inquiry.json "prior" and "kertaus" — the slot's one new skill is the logarithm and powers of ten, but neither the prerequisites nor the retrieval item touch it (the retrieval asks about amplitude). The lesson gives lg one paragraph and a calculator tip, and the student first uses 10^9,6 in the Esimerkki — add a prior item on powers of ten and lg, or a small lg/10^x check before the example. Minor.
3. inquiry.json ennuste-1, ennuste-2 — the correct option's own text states the key insight ("nelinkertainen intensiteettiero näkyy vain muutamana desibelinä"), and the 22 dB option states the inverse-square law. Commitment is gated, but the options carry the reasoning the student should produce; word the options as bare values with a short premise. Minor.
4. inquiry.json koe-1, koe-2 — the sim only evaluates I = NP/(4πr²) and L = 10 lg(I/I₀). The experiment can refute the prediction, but the evidence is the formula's arithmetic, not a result that emerges (docs/inquiry-spec brief). Acceptable here because the surprise (few dB) is real; a future version could add a task where the student reads the L(r) graph and finds the distance giving a target level. Minor.
5. inquiry.json tarkistus-3 model — the last third of the model answer (the perceived "puolet", "noin kolmanneksen hiljaisemmalta") goes beyond the lesson text and the four criteria, and reads as self-contradictory ("kumpikaan tulkinta ei täsmää"). Cut to the intensity and level argument the criteria assess. Minor.

## Checked
- Learning path: prerequisites, hook and opening question answered by the Kuulokynnys, Desibeliasteikko and example sections.
- Predictions can be refuted: koe-1 and koe-2 lock the right parameters, and the model values 90,0, 84,0, 77,9, 93,0 and 100,0 dB match the formula.
- Worked example is staged (seven stages, one step each, symbols before numbers); the figures 3,98·10⁻³ W/m² and 5,00 W are correct.
- siirto task (0,97 dB), hints and the two mistake values are consistent and progressive; the solution is followable.
- Etsi virhe: each distractor's feedback repairs its own misconception.
- Exit ticket and checks 1–2 test the core idea (not adding dB, the meaning of 0 dB); the explain criteria are observable.
- Finnish: terms, cases after number+unit and reading level are fine, with no errors found.
- Not opened: the simulation and the page captures (I relied on the packet's tests and the figure aria-labels). Exercises not judged (separate set).

## Scores
- 2 Activities and learning path: 4 — the predictions are real and the investigation lets them be refuted; the sim only computes the formula (finding 4).
- 3 Lesson form: 4 — staged example and figures are in place; one over-long, off-goal paragraph (finding 1).
- 4 Exercises and checks: 4 — the feedback repairs the misconceptions; the model answer in check 3 is muddled (finding 5).
- 5 Finnish: 5 — no defects found.
- 6 Phone usability: 4 — layout checks pass at 360 px; captures not viewed by me.
Findings: no Critical, no Major, five Minor.
