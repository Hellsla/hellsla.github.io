VERDICT: PASS
CONTENT-HASH: df0c81bb4f76cd0b

## Blocking
None. This is a delta review of the new block *Mihin moduuleihin tehtävät jakautuvat* (pie figure and note) since base 8bf5391efe. The rest of the unit's PASS stands.

## Polish
- Koe, "Kokeen rakenne ja pisteytys": "15, 20 tai 30 pistettä" is the general reaaliaine rule, but the physics structure listed under it has no 30-point task (20 + 4 · 15 + 2 · 20 = 120). The hedge keeps this from being wrong. (6)
- Carried over, no change: in s1, Hyväksytään myös says the precision of $214\,\text{W}$ follows from the a-part, but the limiting value is $18\,\text{N}$. In s3 c, the $6{,}0\,\text{h}$ is a span the task sets and is exact. Two figures still follow from $0{,}50\,\text{kg}$.
- New, not blocking (approved wording, only a note): "luokiteltu yhteen pääosaan" means a main module. It sits right after a section where "Osa I–III" names the parts of the exam, so a reader could take "pääosa" to mean an exam part. "Päämoduuliin" would be unambiguous, if the teacher ever reopens the text. (6)

## Checked
- Hash at start and end: `units.py hash fy9-koe --lang fi` gave df0c81bb4f76cd0b both times. `git diff 8bf5391efe 75e44dddf4` covers the whole delta; nothing in the unit changed between 75e44dd and HEAD.
- Percentages: one script computed 100·n/160 from `PIE` (4, 9, 24, 25, 27, 22, 24, 25; sum 160): 2,5 · 5,625 · 15,0 · 15,625 · 16,875 · 13,75 · 15,0 · 15,625. Round half up gives 3 · 6 · 15 · 16 · 17 · 14 · 15 · 16, which sum to 102 (rounding only). The code's `int(100*v/total + 0.5)` is round half up, and 2,5 is exact in binary, so FY1 gives 3.
- Slices: the same script recomputed every arc end point from 40° clockwise from the top. All eight `path`s match within 0,5 SVG units (the `n()` rounding), so each slice angle is proportional to its count.
- Figure = text = aria-label: the labels FY1…FY8 with their percentages, the aria-label's eight values, "2–11", "16", "160" and "pyöristetyt/rounded" agree with each other and with the intro sentence. The leader line of each label starts at its own slice's mid-angle.
- Exam-structure consistency: Kokeen rakenne says 11 tasks, with Osa I compulsory (one task), Osa II 4 of 7 and Osa III 2 of 3. So tasks 2–11 are the 10 optional tasks, of which 6 are answered, and 16 × 10 = 160. Spring 2019 – autumn 2026 is 8 years × 2 = 16 exams. "Optional tasks" is right. Whether every exam since 2019 numbered its optional tasks exactly 2–11 is the teacher's data; I could not verify it here (no source in the repo), and the block's note marks it as a preliminary classification.
- The claim "one main module, although many tasks combine several" is correct framing for a single-label count and leaves no wrong picture. No physics claim is made.
- Screenshots `docs/audits/44-6/fi-jalkeen-390.png`, `en-jalkeen-1280.png` and `fi-easy-jalkeen-1280.png` show the rendered labels with the same eight values, and no label overlaps another or a slice.
- Translation: not applicable (Finnish source).
