# 117.8: English symbols F_d (air or liquid resistance) and F_b (buoyancy)

Teacher's decision 2026-12-26 (B 1100): "F_d ja F_b kaikkialla" on the English pages. Finnish and fi-easy keep their symbols.
FY4's own files are another session's work and are not touched here.

Searched: `content/en`, `lang/en.json`, `glossary.json`, `assets/sims`, `lessons/` (figure and answer code), `rutiinit/`,
`kortit/en`, `jaksot/`, and the built English site (`site/en`, text, alternative texts, embedded data, search index).
Meaning was read for every hit; nothing was replaced blindly.

## Changed

| Where | Now | Meaning | New |
|---|---|---|---|
| `content/en/units/fy9-voimat`: unit.md (figures), inquiry.json, kalvot.json, sovella/solutions.md, sovella/tasks.json | F_v | air resistance | F_d |
| `content/en/units/fy9-voimat`: figures.json, kalvot_figures.json (labels of the shared figure code and force-diagram specs) | F_v | air resistance | F_d |
| `content/en/units/fy9-harjoituskoe`: sovella/solutions.md (text, figures, graph), sovella/tasks.json, figures.json | F_v | air resistance on coffee filters | F_d |
| `content/en/FY9/pankki/fy9-voimat.json` | F_v | air resistance | F_d |
| `content/en/units/fy9-kaasut`: sovella/solutions.md, sovella/tasks.json | F_buoyant | buoyancy | F_b |
| `content/en/FY9/rutiinit/fy9-r-noste.json` (solution, alternative text) | F_n ("noste") | buoyancy | F_b |
| `assets/pics/fy9/fy9-rutiini-noste.en.webp` (new; the Finnish picture is unchanged) | F_n in the picture | buoyancy | F_b |
| shared: `scripts/build.py` | unit pages did not read the force-diagram symbols of figures.json | | they do, as lesson pages already did |

## Not in this pull request: three strings for the FY4 session

`fy4-lang-en.patch` (apply with `git apply` from the repository root) changes `lang/en.json`:

| Key | Now | Meaning | New |
|---|---|---|---|
| sims.fy4-5 `lukemat` (the simulation of fy4-14) | F_v | air resistance | F_d |
| sims.fy4-17 `F_noste`, `lukemat` | F_buoyancy | buoyancy | F_b |

The strings are in the content hash of en/fy4-14 and en/fy4-17, so the change makes both lessons' reviews stale and the pages
would leave the English site until reviewed. It has to merge together with those FY4 reviews, which belong to the other session.

## Merge order: after the FY4 pull request

Task p-15 of the FY9 task bank shows the FY4 figure `fy4-14/pudotus`. Its English label changes in the FY4 session's pull request
(branch `claude/korjaukset-fy3-4`, commit 8318467e85, `content/en/FY4/fy4-14/figures.json`). Until that has merged, p-15's text
says F_d and its figure F_v, so this pull request merges after it. The bank's science and visual passes rest on that condition.

## Left as they are

| Where | Symbol | Meaning, why it stays |
|---|---|---|
| fy5-8 (lesson, tasks, figures, slides, simulation, tests), `lang/*.json` sims.fy5-8 | F_v | force stretching a spring |
| fy9-mittaaminen sovella; FY9/pankki/fy9-aallot.json | F_v | force stretching a spring |
| fy5-2 (inquiry, figures, simulation, `lang/en.json` sims.fy5-2) | F_b | force of the box on the plank; the text says so where it is used |
| fy5-2, FY5 koe | F_d | force of the diver on the board; the text says so where it is used |
| fy5-2 | F_n | force of the nail; explained |
| FY6 fy6-10 and koe, fy9-sahkokentta | F_B | force on sphere B (capital B) |
| FY7 fy7-4, FY14 magnetic simulation | F_B | magnetic force (capital B) |
| fy3-2, fy7-6, fy9-magnetismi-valo, formula page, search index | F v | the product F·v (power) |
| fy9-kaasut | F_p | force of a pressure difference |
| `glossary.json`, `lessons/tutkimukset/fy10-muotokerroin` | F_v, F_noste | Finnish only; no English page |
| `lessons/` figure and answer code, `scripts/fbdspec.py` and its tests | F_v, F_noste | the language-neutral spec; English labels come from figures.json |
| FY4 (content, lessons, simulations, `kortit/en/fy4.json`) | various | the other session's files |

## Checked: no page uses F_d or F_b for something else without saying what it is

The two other uses (fy5-2 F_b box, fy5-2 and FY5 koe F_d diver) are named in the text beside them. Neither page shows air resistance or buoyancy.
