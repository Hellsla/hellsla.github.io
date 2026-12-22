# 71.10d — TSC Lesson 4 · Meet Your Transatlantic Team (B 357); PR #1247

Only `jaksot/transatlantic/lessons/lesson-04.json`, two drawn figures (`kuvat/team-of-teams.svg`, `kuvat/time-gap.svg`), this folder and the queue row.

- Reviews (round 2, current page): `science.md` PASS, `pedagogy.md` PASS, `visual.md` PASS (round 1 was FAIL on all three; fixes listed in each report).
- Checks: `jaksot.py` OK; `check_layout.py` OK at 360, 390, 768, 1024, 1280, 1920; `test_notation.py` OK; screenshots `shots/lesson-4-390-after.png`, `lesson-4-1280-after.png` (no "before": the page is new).
- `test_jaksot.py` fails one line that is not this PR's: line 279 ("the pages without stages are drawn as before") takes Lesson 2 as the only page with stages (`n != LESSON`), so any second lesson page fails it. A shared change (`scripts/`) for the coordinator: compare against every lesson page. Not touched here.
- Not verified by a source (hosts blocked here): UTC offsets and clock-change dates (standard facts, stated as given data); Verne's book is not linked (edition to be chosen).
- Images: both drawn in the site palette, no NASA/ESA image used; no names, logos or promises; nothing collected.
