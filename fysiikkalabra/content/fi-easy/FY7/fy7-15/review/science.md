VERDICT: PASS
CONTENT-HASH: 66ff8238d8c749e9

## Blocking

## Polish
- inquiry.json, ennuste-kierto, option 1 feedback — "jäljellä olisi kaksi kolmasosaa eli 33,3 % lampun valosta" equates two thirds with 33.3 % without naming the first base — "kaksi kolmasosaa ensimmäisen kalvon läpäisemästä valosta eli 33,3 % lampun valosta".
- inquiry.json:446 — "kallistaa eli kääntää päätään sivulle 90°": turning the head sideways does not rotate the transmission axes, tilting does — "kallistaa päätään olkapäätä kohti 90°".
- assets/sims/fy7/fy7-15/sim.js:19 — the readout of the angle between two axes is |θ3 − θ1|, so 180° is shown when the axes coincide (cos² is right) — show min(d, 180° − d).
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says 359 lx, the code gives about 360,7 lx — correct the comment.

## Checked
- Judged the changes since the last report (commits 9a420b2457 and 9aeae7cdca to now, review and exercise files excluded); the rest stands on the earlier PASS. Hash identical at the start and the end.
- New figure polarisaattorit: field amplitudes 56; 48.5; 24.2 are A, A cos 30° and A cos 30° sin 30°, so the vectors are to scale as the alt text says, and each projection line is perpendicular to the new axis.
- Its labels: half of I0 after the first film, then I3 < I2 < I0/2, true for every oblique ideal film; ideal films are stated in the alt text and the section. The unpolarised field is drawn in all perpendicular directions.
- The new sentence (after each film the field oscillates along its transmission axis) agrees with the paragraph on crossed polarisers.
- Prediction ennuste-kierto: 50; 46.65; 37.5; 12.5; 0 % at 0°, 15°, 30°, 60°, 90°; linear model 33.3 % at 30°. One correct option; the others' feedback is right.
- Prediction ennuste-yksi and koe-kalvo: only θ1 varies, i1 is in simState and stays 50 %. One correct option.
- Conclusion model answer: drops of 12.5, 25 and 12.5 percentage points are right; three films give 12.5 %.
- Lens task: 12.5 % at 60° and the four criteria match what is asked.
- Prior cards (transverse wave, components, cosine, Snell) are right. The goal no longer ties displays and 3D glasses to reflected light.
- Overview figure polariser: the foreshortening of the arrows changes only the drawing.
