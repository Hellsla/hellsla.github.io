VERDICT: PASS
CONTENT-HASH: 8f14c57c2ec72c85

## Blocking
None. This is a delta review of the new block *Mihin moduuleihin tehtävät kuuluvat* (pie figure and note) since base 8bf5391efe. The rest of the unit's PASS stands.

## Polish
- **s1 c and s3 c, "Hyväksytään myös":** both still give the precision point for a reason that is wrong. In s1 c the reason is a-kohdan tulos, but $18\,\text{N}$ is the value that limits the answer. In s3 c the reason is $15{,}0\,\text{K}$, but $0{,}50\,\text{kg}$ limits the answer.
- **s3 c Vastaus:** it names "ajassa $6{,}0\,\text{h}$" as a value that limits the answer. The task sets this time, so it is exact.
- **s4 a:** the plan heats the water to $90\,{}^\circ\text{C}$, but it reads the end temperature "kun keitin on sammunut".
- **testi-16, option 4 feedback:** it gives where the meters are connected as the reason they barely change the circuit. The real reason is their resistances.
- **pred-2:** the prompt does not say the sled starts from rest (category C).
- New, not blocking (approved wording, only a note): "laitettu yhteen pääosaan" means a main module. Right after the exam's "Osa I–III", an S2 reader may take "pääosa" to mean an exam part. "Päämoduuliin" would be clearer, if the teacher reopens the text. (6)

## Checked
- Hash at start and end: `units.py hash fy9-koe --lang fi-easy` gave 8f14c57c2ec72c85 both times. `git diff 8bf5391efe 75e44dddf4` covers the whole delta; nothing in the unit changed between 75e44dd and HEAD.
- Percentages: one script computed 100·n/160 from `PIE` (4, 9, 24, 25, 27, 22, 24, 25; sum 160): 2,5 · 5,625 · 15,0 · 15,625 · 16,875 · 13,75 · 15,0 · 15,625. Round half up gives 3 · 6 · 15 · 16 · 17 · 14 · 15 · 16, which sum to 102 (rounding only). The code's `int(100*v/total + 0.5)` is round half up, and 2,5 is exact in binary, so FY1 gives 3.
- Slices: the same script recomputed every arc end point from 40° clockwise from the top. All eight `path`s match within 0,5 SVG units (the `n()` rounding), so each slice angle is proportional to its count.
- Figure = text = aria-label: the labels FY1…FY8 with their percentages, the aria-label's eight values, "2–11", "16", "160" and "pyöristetyt/rounded" agree with each other and with the intro sentence. The leader line of each label starts at its own slice's mid-angle.
- Exam-structure consistency: Kokeen rakenne says 11 tasks, with Osa I compulsory (one task), Osa II 4 of 7 and Osa III 2 of 3. So tasks 2–11 are the 10 optional tasks, of which 6 are answered, and 16 × 10 = 160. Spring 2019 – autumn 2026 is 8 years × 2 = 16 exams. "Optional tasks" is right. Whether every exam since 2019 numbered its optional tasks exactly 2–11 is the teacher's data; I could not verify it here (no source in the repo), and the block's note marks it as a preliminary classification.
- The claim "one main module, although many tasks combine several" is correct framing for a single-label count and leaves no wrong picture. No physics claim is made.
- Screenshots `docs/audits/44-6/fi-jalkeen-390.png`, `en-jalkeen-1280.png` and `fi-easy-jalkeen-1280.png` show the rendered labels with the same eight values, and no label overlaps another or a slice.
- Translation against fi: same facts and numbers (tasks 2–11, 16 exams, spring 2019 – autumn 2026, 160 tasks, eight percentages, "Luvut on pyöristetty", preliminary and not official). The aria-label in unit.md equals the figures.json translation.
