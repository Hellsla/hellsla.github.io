# Queue items 115.D–F, and two small fixes found in #2293 (valtuutus B 910, row B 1270)

## Screenshots
- `kasitteet-390.png`, `kasitteet-1280.png`: concept cards, no topic chosen (no "Aloita", no "Tyhjennä").
- `kasitteet-390-valittu.png`, `kasitteet-1280-valittu.png`: one topic chosen.
- `yksikko-turns-390.png`: the corrected unit beside the answer field (en, fy9-magnetismi-valo s15 a).

## Fix 1: the word unit in English answer fields
`scripts/practice.py` now allows one fixed word pair in a translation (`UNIT_WORDS`: en `kierrosta` → `turns`).
Every other unit must still equal the Finnish one (`scripts/test_practice.py`).

| Place | Before | After |
|---|---|---|
| `content/en/FY7/koe/tasks.json`, fy7-k4 c, answer N, `unit` | `kierrosta` | `turns` |
| `content/en/FY7/koe/tasks.json`, fy7-k6 b, answer N, `unit` | `kierrosta` | `turns` |
| `content/en/units/fy9-magnetismi-valo/sovella/tasks.json`, s15 a, `unit` | `kierrosta` | `turns` |

Delta reviews of these three values by all three reviewers: PASS (reports beside the content).

## Fix 2: the English name of the experiment button
The accessible name must contain the visible text "Set up".

| Place | Before | After |
|---|---|---|
| `lang/en.json`, `exp_start` | `Set the initial state` | `Set up the initial state` |

fi and fi-easy ("Aseta alkutila", visible "Alkutila") already contain the visible text: unchanged.

## Fix 3: the yellow box of the reasonableness step on English pages
`templates/site.css` styled only the Finnish step key `järkevyys`. Both selectors now name the English keys too:
`reasonableness` (label "Reasonableness", physics) and `sense-check` (label "Sense check", chemistry). No other
step key is styled by name. `scripts/test_practice.py` checks the selectors.

Pictures: `jarkevyys-fysiikka-en-390.png` (en fy1-2), `jarkevyys-kemia-en-390.png` (en ke1-1).

## Fix 4: narrow data tables in exercises
Cause: an exercise's data table is `display: block` with a 17 rem floor (`site.css`), but the table inside that frame
is only as wide as its content, so the caption wrapped into a narrow column and two columns nearly touched. Now the
caption sets the table's least width (16 rem) and the frame goes around the table (screen only; a table beside a
figure and print are unchanged). No extra cell padding: tried, it pushed 55 tables at 360 px into the stacked view.

Measured on all 363 pages with such a table (1365 tables) at 360, 390 and 1280 px, then the 78 pages at risk again
with the final rule at 360 and 390 px: no table scrolls sideways, none is newly stacked, no page is wider than the
screen. The new fy8-6-L2-11 and fy6-6-L2-10 (their branches) were drawn with their data: one-line caption, no scroll.
`scripts/test_home.py` checks a two-column and a seven-column table at 360, 390 and 1280 px.

Pictures at 390 px: `taulukko-ennen-*.png`, `taulukko-jalkeen-*.png`.

The box cost English text about 32 px, and wide inline formulas were clipped at 390 px (run 53255902739: en fy3-9,
fy6-9, fy7-10, fy14-fotoni, fy14-big-machines). Up to 600 px the box now takes its border and side padding from the
box around the solution, so its text column is as wide as the other steps'.
