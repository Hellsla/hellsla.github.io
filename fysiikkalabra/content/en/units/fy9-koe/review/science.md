VERDICT: PASS
CONTENT-HASH: 6a31457270b02d57

## Blocking
None. This is a delta review of the new block *Which modules the tasks come from* (pie figure and note) since base 8bf5391efe. The rest of the unit's PASS stands.

## Polish
- Carried, still open: in s1 *Hyväksytään myös*, accepting 214 W with its precision "justified by the result of part a" contradicts the c rubric, which asks for two figures because of the 18 N force.
- Carried, still open: in s3 c, the answer and *Hyväksytään myös* justify two figures partly by "the time 6.0 h". The task sets that time span ("six hours later"), so it is exact (NOTES §2). The mass 0.50 kg alone gives two figures.
- Carried: in the experimental example, adding "timing from the moment of release" and "air resistance negligible" would complete the conditions of h = ½gt². (C-level.)

## Checked
- Hash at start and end: `units.py hash fy9-koe --lang en` gave 6a31457270b02d57 both times. `git diff 8bf5391efe 75e44dddf4` covers the whole delta; nothing in the unit changed between 75e44dd and HEAD.
- Percentages: one script computed 100·n/160 from `PIE` (4, 9, 24, 25, 27, 22, 24, 25; sum 160): 2,5 · 5,625 · 15,0 · 15,625 · 16,875 · 13,75 · 15,0 · 15,625. Round half up gives 3 · 6 · 15 · 16 · 17 · 14 · 15 · 16, which sum to 102 (rounding only). The code's `int(100*v/total + 0.5)` is round half up, and 2,5 is exact in binary, so FY1 gives 3.
- Slices: the same script recomputed every arc end point from 40° clockwise from the top. All eight `path`s match within 0,5 SVG units (the `n()` rounding), so each slice angle is proportional to its count.
- Figure = text = aria-label: the labels FY1…FY8 with their percentages, the aria-label's eight values, "2–11", "16", "160" and "pyöristetyt/rounded" agree with each other and with the intro sentence. The leader line of each label starts at its own slice's mid-angle.
- Exam-structure consistency: Kokeen rakenne says 11 tasks, with Osa I compulsory (one task), Osa II 4 of 7 and Osa III 2 of 3. So tasks 2–11 are the 10 optional tasks, of which 6 are answered, and 16 × 10 = 160. Spring 2019 – autumn 2026 is 8 years × 2 = 16 exams. "Optional tasks" is right. Whether every exam since 2019 numbered its optional tasks exactly 2–11 is the teacher's data; I could not verify it here (no source in the repo), and the block's note marks it as a preliminary classification.
- The claim "one main module, although many tasks combine several" is correct framing for a single-label count and leaves no wrong picture. No physics claim is made.
- Screenshots `docs/audits/44-6/fi-jalkeen-390.png`, `en-jalkeen-1280.png` and `fi-easy-jalkeen-1280.png` show the rendered labels with the same eight values, and no label overlaps another or a slice.
- Translation against fi: same facts and numbers (tasks 2–11, 16 exams, spring 2019 – autumn 2026, 160 tasks, one main module, eight percentages, "preliminary classification, not an official YTL statistic"). "Main module" renders "pääosa" correctly. figures.json maps the fi aria-label to the en one word for word in meaning.
