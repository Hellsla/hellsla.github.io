VERDICT: PASS
CONTENT-HASH: e58b44db72323e98

## Blocking

## Polish
- inquiry.json, `tarkistus-3` — the last criterion ("Luen kokeen 1 taulukosta …") names a method the prompt does not mention. Add "Käytä kokeen 1 taulukkoa" to the last question, or word the criterion "Kerron kokeen 1 taulukon tai laskun perusteella …", so that a student who calculates the share is also right.
- inquiry.json, `ennuste-kierto` (correct option) and `johtopaatos` (criterion), and lesson.md, Malusin laki — "aluksi hitaasti ja sitten nopeammin" leaves out that the decrease slows again near 90°, as the option's graph and the `johtopaatos` model answer show. Add "ja lopussa taas hitaammin". (Repeated.)
- assets/sims/fy7/fy7-15/sim.js, `state()` — with two polarisers the angle between the axes is given as |θ3 − θ1|: at θ3 = 180° it reads 180° although the axes coincide. Show min(d, 180° − d). (Repeated.)
- lessons/FY7/fy7-15/lesson-answers.py, `fit-slope` — the comment says "≈ 359 lx"; the fit gives 360,7 lx. (Repeated.)

## Checked
- Scope: the change since hash 02a114085dad4f89, commit 31e413f714, and what it touches; the rest stands from round 2.
- Round 2's blocking item is fixed: `tarkistus-3` no longer needs Malus's law. The share 12,5 % at 60° is read from koe 1, whose intro asks for that row, and the model answer and last criterion agree.
- The two situations match: unpolarised light, two ideal polarisers, 60° between the axes, share of the original intensity.
- `ennuste-kierto` new prompt: unpolarised lamp light, two films, axes first parallel; one correct option, and the feedback values 50,0; 46,7; 37,5; 12,5; 0 % and the linear 33,3 % recomputed.
- `ennuste-kierto` is revealed after `koe-1`, `ennuste-yksi` after `koe-kalvo`: each experiment measures what its prediction needs.
- `koe-1` varies θ3 only (n, θ1 locked) and records I1 and I3; `koe-kalvo` varies θ1 only (n, θ2, θ3 locked) and records I1. By the simulation's code I1 = 50,0 % at every θ1.
- References after the swap agree: titles, "Testaa ennuste 1/2/3", `malus-koe` (37,5 %), `johtopaatos`, `pohdi`.
