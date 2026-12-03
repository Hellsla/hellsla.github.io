VERDICT: FAIL
CONTENT-HASH: 8df177d66909339f

## Blocking
- inquiry.json pred-2 (prompt) — the prompt states "sen kiihtyvyys on koko ajan -2,0 m/s²" and that v = 0 at t = 3,0 s, so the question "mikä on kiihtyvyys sillä hetkellä" is answered before the student commits. The options "a = 0" and "a muuttuu positiiviseksi" contradict the prompt, so they cannot attract anyone and the misconception (a = 0 when v = 0) is never really predicted; the correct option is also the longest and most detailed. Fix: give only v0 = 6,0 m/s and the constant force or a constant a without its value at the turning point, or drop "koko ajan" and ask the student to say what a is at v = 0 before showing the table. Experiment 2 then refutes the misconception honestly.

## Polish
- inquiry.json exp-3 question — the prompt already gives the tangent's end points (1,8 s; 1,8 m) and (4,2 s; 16 m), so the student reads nothing from the graph, though the experiment's aim is reading a tangent. Say "lue tangentin kaksi pistettä simulaatiosta" and let the answer tolerance absorb the reading. The prompt's "16 m" also differs from the hint and solution's 16,2 m; "Piirrä kuvaajasta lukemillasi pisteillä tangentin kulmakerroin" is unclear Finnish. Fix: "Laske tangentin kulmakerroin lukemillasi pisteillä."
- lesson.md:197 — the gull multiple-exposure photo is not tied to any question or to the text (the gull accelerates along water, not a free fall). Either give it a caption that asks something (read the spacing) or move it next to the strobe figure.
- Workload — two predictions, three experiments, a polynomial fit, an example, an error item, a transfer task, three checks and the exercises is heavy for one lesson. Make exp-3 optional or put it inside "Lisää tutkittavaa".
- inquiry.json exp-2 question — the correct option is the longest; shorten it to match the distractors.
- lesson.md:157 — "Vapaa pudotus" gives 1 : 3 : 5 : 7 as a rule without the link to exp-1's 1 : 3 : 5 data; add one sentence ("sama kuin kokeessa 1").

## Checked
- Path: prerequisites (fy4-1 velocity from graph) support the hook; the opening question is answered in the theory and in check-3.
- pred-1 is a real prediction: four distractors based on the constant-distance, ordinal and t² misconceptions; feedback uses model values.
- exp-1 can refute pred-1; exp-2 can refute pred-2's wrong options once the prompt is fixed.
- The fit task (putoaminen) is authentic data; the 10,4 and 4,88 mistakes are real.
- The example has 7 stages, symbolic first, the negative root is rejected and the check is by mean velocity.
- Etsi virhe and the aircraft transfer task have hints and common-mistake feedback; solutions complete.
- The exit ticket tests the three core ideas (sign, mass independence, tangent).
- Finnish: terms agree with the glossary; no case errors found.
- Figures and the 360/1280 px captures were not opened; the layout checks passed.

## Scores
- 2 Learning path and activities: 3. pred-2 discloses its answer (Critical-for-the-activity, Major in the standard); exp-3 reads nothing from the graph (Minor).
- 3 Lesson form: 4. Staged example and figures fit; the gull photo is decorative (Minor).
- 4 Exercises, checks and exit ticket: 4. Clear misconception-based feedback (Minor: longest correct option).
- 5 Finnish: 4. One unclear sentence (Minor).
- 6 Phone usability: 4. Checks pass; captures not opened by me.
