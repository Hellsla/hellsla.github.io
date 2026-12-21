VERDICT: PASS
CONTENT-HASH: 90022d3c133db139

## Blocking
None.

## Polish
- fy6-k7 d, solution (same in the Finnish): "voi vapauttaa sen" overstates that one tool releases all $10\,\text{kWh}$; "suuren osan siitä" is accurate.

## Checked
Delta re-review of the version `ef373dd34d9993c8`, which failed on two blockers.
- fy6-k7 c, task text: "eli lämmöksi" is gone. The text now says only "sisäenergiaksi" and is identical to the Finnish. It agrees with the solution, where the energy then "siirtyy lämpönä ympäristöön". Blocker 1 is fixed.
- fy6-k7 d, task text: "Suojajänniteraja on jännite, jota pienempi jännite ei yleensä aiheuta vaarallista sähköiskua kuivissa oloissa." The gloss now names the risk (electric shock) and the condition (dry). It no longer calls the battery harmless, and it agrees with the solution and the rubric (skin moisture, current path, stored energy, short circuit). Blocker 2 is fixed.
- fy6-k6 e, last criterion: the charge is now "jakautunut pallossa joka suunnassa samalla tavalla keskipisteestä katsottuna", which is a correct description of spherical symmetry.
- Nothing else changed: putting the three old lines back into `tasks.json` in memory gives exactly the hash `ef373dd34d9993c8`. `solutions.md`, `figures.json`, `figures.py` and `answers.py` are therefore the versions already reviewed.
- Compared `tasks.json` with `content/fi/FY6/koe` again by script: same structure, and every number, answer, tolerance, point value and correct-option index is identical.
- Recomputed the parts touched: $5000/51{,}2 = 97{,}7\,\text{A}$, $0{,}012 \cdot 97{,}7^2 = 114\,\text{W}$, $51{,}2/0{,}0080 = 6400\,\text{A}$; all agree with the solutions.
- The earlier full check (all calculated answers, options, rubrics, scope) still holds for the unchanged content. Rendered figures were not viewed.
- Hash the same at the start and the end.
