# 71.10c — TSC Lesson 3 (Satellites: Eyes in the Sky); PR #1249

Files: `jaksot/transatlantic/lessons/lesson-03.json`, four drawn figures `jaksot/transatlantic/kuvat/l03-*.svg` (the kuva loader reads `kuvat/`, not `assets/pics/`; names are prefixed `l03-` so lesson PRs never collide).
Before: no Lesson 3 page existed, so there is no "before" shot; `shots/` has the page after (390 and 1280 px, figures and opened boxes).

## Reviews (three independent, delta round after fixes)
Round 1 (`round1/`): science FAIL, pedagogy FAIL, visual FAIL; all blocking items fixed (prediction no longer given away, lake answers not in the frame example, take-home design for challenge and exercises, pixel area 90 → about 8000 times, heat-in-satellite wording, LaTeX in table heads, figure 3 geometry). Round 2 (current `science.md`, `pedagogy.md`, `visual.md`): all PASS, only polish left.
Deterministic: `check_layout.py` OK at 360, 390, 640, 768, 1024, 1280, 1440, 1920; `jaksot.py` OK. `test_jaksot.py`: one failure, not caused by the content (see below).

## For the coordinator (shared, not done here)
1. `scripts/test_jaksot.py` line "the pages without stages are drawn as before" excludes only Lesson 2 (`n != LESSON`) and fails for any other lesson page with a stage bar. Every lesson PR hits it; it needs a shared fix first.
2. Flight Plan card for Lesson 3 has no `href` (`jakso.json`, shared).
3. The blueprint asks for an orbit simulation. A `simulaatio` block needs `assets/sims/transatlantic/<name>/`; not in my file list, so the lesson uses a calculation table (and the FY5 chapter has the repo's orbit simulation). Its own PR if wanted.
4. Real satellite images could not be fetched (NASA Earth Observatory host is blocked in this session). The lesson uses a drawn, labelled image pair that teaches the method. Real images and an open-data link list can come when the host is allowed. Finnish satellite research and the CanSat are left out (no source read; blueprint says nothing about CanSat).
5. Sources read: ESA "Types of orbits" (opened). The 20 200 km height is given as an example in the tasks (gps.gov was blocked). G, M, R are the FY5 chapter's course values.
