VERDICT: PASS
CONTENT-HASH: d4daf68bdbf21366

## Blocking
(none)

## Polish
- inquiry.json siirto (Sovella: aika, etäisyys ja suoja yhdessä), Vastaus — "5\,\text{min}$" is not in the list of three-figure data, which is right (time span set by the task is exact), but the solution does not say so. Suggest adding "; työaika 5\,\text{min}$ on tehtävän asettama tarkka aika" to the Vastaus line.
- The earlier Polish items (experiments compute the formula rather than count photons, nine Teoria parts, ennuste-2 distractor, two-question hook, the clumsy sentence about mushrooms in "Suojautuminen") are unchanged by this diff and still stand as optional.

## Checked
- The diff changes only significant-figure notation (1,0→1,00 m, 3,0→3,00 m, 12→12,0 mm, 6,0→6,00 mm) in prompt, hint, two feedbacks and solution; the answer 12,5 µSv and every step are unchanged.
- The task is now consistent with the course's rule: all five data values carry three figures, so the three-figure answer is justified, and the solution now says so concretely instead of calling the ratios exact.
- Mistake feedbacks (37,5 and 25) were updated with the same notation and still repair the slips (distance-ratio not squared, one half-value layer only).
- Hints keep the one-protection-at-a-time order and give no answer before the student acts.
- lesson-answers.py comment matches the new data; the calculation is unchanged.
