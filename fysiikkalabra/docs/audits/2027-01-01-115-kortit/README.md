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
