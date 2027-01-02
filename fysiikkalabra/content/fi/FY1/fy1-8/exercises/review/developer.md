VERDICT: DONE

Added the teacher-approved written tasks fy1-8-L2-08 and fy1-8-L3-06 (fi, en, fi-easy); nothing existing changed.

- `exercises/exercises.json` (3 languages): the two tasks with hints; `answer` is quoted from the model answer; `kind` experiment.
- `exercises/solutions.md` (3 languages): their model solutions.
- `lessons/FY1/fy1-8/figures.py`: new task figure `rubber-band`.
- `figures.json` (en, fi-easy): labels and alt text.
- `answers.py`: unchanged (no numeric answers).

Checks: lint, latex, i18n, answer positions and layout ok in `check_lesson.py`; build and inquiry (60 passed) run in CI's image, because the session Python lacks `markdown` and `playwright`. `check_solutions.py` ok. Lint warns that the two model answers exceed 60 words per paragraph; the approved wording was kept.
