VERDICT: PASS
CONTENT-HASH: 7a3ea44cfb0dfaf5

## Blocking
None.

## Polish
1. exp-1 intro asks for rows n = 1, 5 and 40, but pred-1 feedback already quotes "alle 0,01 s" and "-0,22 s". That is fine after commitment. The correct-option text of the exp-1 question gives away the pattern in the same sentence as the observation ("asettuu noin 0,25 s:iin"). The distractors are good, but a student can pick it without reading the table. Consider the plain wording "vaihteluvälin puolikas ei pienene".
2. The sim shows the true time T (green dashed line) from the first frame. The model text says so. A student can still read the systematic error straight off the figure in exp-2, so the later "compare with a known reference" point is weaker. An optional "hide T" toggle would help.
3. The thermometer data task ("data") is the only evidence of how a systematic error is noticed. It stands in Tutki without an `after` link from the conclusion's prerequisites. This works as it is; the conclusion could name it in `after`.
4. check-2 (numeric): the answer is 2,08 %, but the solution rounds to "2 %" with tolerance 0,1. This is consistent with the rounding rule, but a student who types 2 is accepted only by tolerance. Say "yhden merkitsevän numeron tarkkuudella" in the prompt.

## Checked
- Path: hook with the classroom phenomenon, retrieval of significant figures through the same situation, then two predictions that experiments 1 and 2 can refute, each with the pre-committed `min` 3.
- Variable control: sat and sys are locked while n varies in exp-1 and exp-2. exp-3 (optional) varies sat with n and sys locked.
- Each distractor is a real misconception: errors accumulate, the mean converges to the true value, repeats remove everything. Feedback repairs it with the model's own numbers. Option wording does not reveal the answer before the student commits.
- The conclusion explain criteria are observable and match the prompt. check-3 has a model answer and criteria that match what it asks. The three checks cover concept, calculation and explanation. The resolution-versus-uncertainty check (check-c2) tests a documented misconception.
- Slot goals are covered: gross, random and systematic error; repeatability; correction of a systematic error; reading uncertainty; relative uncertainty. Workload is about one lesson (optional exp-3, "Etsi virhe" skippable).
- Staged worked example with seven stages, symbolic before numeric. The "Järkevyys" stage notes the outlier at 3,31 s and that repeats reveal only random error.
- Figures seen at 390 px: hero (classroom, ten stopwatches), error-types (scale-true, two rows), range-half, zero-scale, example-plot. They are legible and uncluttered, and the label text is LaTeX. Colour is paired with position and labels.
- Sim at 390 px: picture, controls and key values show. Usage, assumptions and calculation sit in closed boxes and the visible lead is under 30 words. Values are named model values.
- Finnish reads well. Terms match the glossary: mittausvirhe, karkea virhe, toistettavuus, oikeellisuus.
- The exit ticket's three questions are consistent with the lesson (0,5 g correction, 19,9 g; 2 %).
- Hash unchanged at the end.
