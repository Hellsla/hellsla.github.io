VERDICT: PASS
CONTENT-HASH: 2c0d171856777383

## Blocking
(none)

## Polish
- inquiry.json `simulaatio.text` — the visible lead is about 48 words, over the 30-word limit of CLAUDE.md "Lesson page" 4, and the #2–#5 captures show it as a block under the closed boxes — cut it to one sentence ("Press Start and watch the readings pile up; compare the mean with the true time.") and leave the rest to Käyttöohje.
- lesson.md "Key idea" first paragraph (about 140 words) and "Common misconception" (about 150 words, three misconceptions in one paragraph) — over the 120-word rule — split the misconception paragraph into three short ones, and put the definition of uncertainty in its own paragraph.
- inquiry.json `pred-2` — the prompt states the stopwatch shows 0.30 s too much, so "above the true time" is almost given away; only the wrong option "repeating removes it" is a live misconception — ask for the direction without the sign (a stopwatch "wrong by a constant amount, not stated") or add an option that mixes up the two kinds of error.
- inquiry.json `exp-3` (optional) — the tolerance 0.03 on 6.2 is tight for a ratio read from three-figure table values — widen it to 0.2 and keep the "6" mistake feedback.
- inquiry.json `pr-numerot` — the correct option's feedback already says "in this chapter you learn to estimate it", which hints at the lesson's answer; it is harmless but could stay silent until after the experiments.

## Checked
- Learning path: the hook asks how to get a reliable result and how to notice a shared stopwatch error. Experiments 1 and 2, the thermometer data and the reflect item answer both. The content stays inside the slot's goals (gross, random and systematic error, repeatability).
- Predictions come before the evidence. Experiment 1 can refute all three wrong options, in particular "the scatter disappears" (half of the range stays at about 0.25 s). Experiment 2 can refute "repeating removes it". Each option's feedback repairs its own misconception.
- Variable control is clean (the other parameters are locked, n or the random error varied). The sim's numbers are called model values, the true time T is labelled as known only to the model, and the sim does more than compute a formula: the mean emerges from the series. Not rechecked, because the packet shows the exp-1 and exp-3 tables.
- The simulation captures (390 and 1280 px) are readable and nothing is clipped. The lab layout at 1280 px puts the sim beside the experiments. The readout and the key values are visible without opening a box.
- Figures (hero, error-types, range-half, zero-scale, example-plot) are legible at 390 px and sit after the paragraphs they explain. The error-types figure does not disclose a task answer.
- The worked example has seven stages with one step each and a complete solution. I checked the arithmetic: sum 19.09 s, mean 3.18 s, ±0.12 s, 3.8 %, five of the six results inside the interval.
- "Gross error" (karkea), the siirto coin task and check-2: the numbers are correct (the 4.31 s series gives 0.09 s against 0.62 s). The mistake feedback is real and specific. Check-c2 separates resolution from uncertainty with misconception distractors.
- Exit ticket: three questions on the core idea (zero correction, why the mean helps, relative uncertainty). The answers are complete.
- The Tarkista explain criteria are observable and match the prompt. Workload is about one lesson (exp-3, the error-finding item and the third check are optional).
- Not judged: Finnish (this is the English version) and the exercise set (reviewed apart).
