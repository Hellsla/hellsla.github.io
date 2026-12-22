VERDICT: PASS
CONTENT-HASH: 54175025d00f903d

## Blocking

## Polish
- inquiry.json check-3 criteria[3] — the fourth criterion ("mistä systemaattisen virheen voi huomata") is not asked by the prompt, so the student is graded on something the question did not request — add "ja mistä systemaattisen virheen voi huomata" to the prompt, or drop the criterion.
- lesson.md "Kaava: Keskiarvo ja virhearvio" — one section carries five formulas (mean, range half, d/2, relative uncertainty, systematic correction). It fits an hour, but the part from "Lukeman epävarmuus" onward is dense and sits after the investigation, which does not practise it. Optional: a short pysähdy item on d/2 or on the correction.
- inquiry.json exp-3 (optional) — the numeric answer 6,2 with tolerance 0,03 requires the student to divide two table values to three digits, and the hint spells out the numbers. A tolerance of about 0,3 would be fairer, since the point is "about six times".
- lesson.md "Karkea virhe" — the topic gets no investigation, only one choice task (`karkea`) in Esimerkit and no check. That is enough for the goal, but a one-line mention in the exit ticket or a check would reinforce it.
- lesson.md Ydinajatus — the paragraph on mittausvirhe/epävarmuus is about 110 words with six sentences on one idea; it could be split in two ("virhe" and "epävarmuus") for a phone reader.

## Checked
- Learning path: the hook (ten stopwatch times, one true time) leads to two predictions (the mean averages out random error; it does not average out systematic error). The theory comes after the evidence and answers the opening question: repeat and average, then compare with a reference value.
- Retrieval of significant figures ties into the phenomenon (2,40 s); each distractor feedback repairs a real misconception.
- Both experiments can refute their predictions: n is varied, sat and sys are locked, and min 3 rows are logged. Exp-1 separates "the mean settles" from "the range does not shrink". Exp-2 gives a numeric check of 0,30 s with mistake feedback.
- The sim captures at 390 and 1280 px show picture, key readouts and sliders. Usage, assumptions and calculation sit behind closed boxes; the T line and mean line are labelled and not colour-only (the legend is in Käyttöohje).
- Figures (error-types, range-half, zero-scale, example-plot) are legible, sit beside their paragraphs and are not answer-giving before the student acts. The error-types figure appears only in Teoria.
- Worked example: seven stages with one step each. The numbers check (sum 19,09 s; ε = 3,8 %; 5 of 6 results inside the interval). Solutions of the transfer task and the checks follow the 7-step form; I recomputed the karkea and siirto numbers.
- Data task (thermometer in ice water) and Etsi virhe test the repeatability/correctness distinction; the exit ticket tests the core idea (systematic vs random, correction, ε).
- Finnish is correct and in glossary terms; the sim values are called model values; case after number+unit is fine.
- Workload: 2 predictions, 2 core experiments, 1 data task, Esimerkit and 2 checks fit about an hour; the rest is optional.
