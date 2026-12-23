VERDICT: PASS
CONTENT-HASH: 08c2891753707613

## Blocking

## Polish
- content/fi/FY5/fy5-14/inquiry.json:231 — still open from the last report: the prompt says "soitetun sävelen", but the student in the text sang a vowel — "lauletun sävelen".

## Checked
- Delta only: osasävel definition, new core example (violin tuned by beats), Doppler example moved to an optional activity, lesson-answers.py.
- Osasävel: the first partial is f₁ and the second, 2f₁, is the first overtone. This agrees with fy5-13 (yläsävel = above the fundamental) and with the spectrum item's feedback.
- Beats: |f − 440| = 3 Hz gives 437 or 443 Hz. Raising the string by 1 Hz gives 2 Hz from 437 and 4 Hz from 443, so slower beats select 437 Hz only.
- Mechanism: tightening raises the wave speed in the string and so the frequency, as in fy5-13. The theory's tuning paragraph says the same.
- The reasonableness check tests the rejected alternative, so it is a real check. The assert in lesson-answers.py tests the same condition.
- Doppler example: the text is the same apart from its heading. Recomputed: 341,10 Hz, 285,78 Hz, 55,3 Hz. Its formulas are in the section marked Lisätiedoksi, so optional status fits.
- inquiry.json: both sections named by the two theory activities exist in lesson.md.
- Hash the same at the start and at the end.
