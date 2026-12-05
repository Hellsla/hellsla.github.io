# Sticky stage bar fix: before / after (work queue 51.1, 2026-12-05)

Page `fy3-9` (built locally), Chromium. `ennen-*` = main's `site.css` and `lesson.js`, `jalkeen-*` = this branch.
Files: `<ennen|jalkeen>-<width>[-sivu]-<n>.png`; widths 1690 (940 high), 1280 (800), 768 (900), 390 (800); `-sivu` = the tasks' side panel open
(from 1100 px); n = 1, 2, 3 for scroll 2400, 5200 and 9000 px.

What changed: the bar's background is opaque (was 92 % with an 8 px blur) with a soft shadow under its edge; the 3 px green progress line is gone from the
compact bar beside the side panel (it stays on the phone bar); no colour or shadow value is new (page `--bg`, the shadow tone of the open list, lighter).
State (lesson.js): a click on Tehtävät beside the panel keeps the mark on Tehtävät after the pin, the panel's scroll or focus marks Tehtävät, the page's own scroll
marks the left stage again; a stage with no required answer is done once its end passes the 35 % line (or at the page's end). Test: `scripts/test_stagebar.py`.
