VERDICT: PASS
CONTENT-HASH: 9cb0de34f923201f

## Blocking

## Polish
- lesson.md:175 (`ydin`, *uppoaa* column): the moving aluminium cube has a long v arrow, but no drag is drawn and the caption states no condition. Add "heti vapautuksen jälkeen" or shorten v (carried over).
- lesson.md:153 (hero iceberg): about 78 % of the iceberg is drawn below the surface, but the exit ticket says about 90 %. Draw about 90 % below if the proportion matters (carried over).
- sim.js:1317 (mercury): the three horizontal sheen bands span the whole tank. The top one lies near the floating steel cube's lower face. A student could read a band as a second level line. Fainter, shorter or slanted bands, like those in the water, would avoid that.
- sim.js:1266: before *Käynnistä*, a free cube shows a nonzero ΣF together with *levossa*. A word such as "ennen vapautusta" would remove the doubt (carried over).

## Checked
- `git diff origin/main` of sim.js: only drawing changed (wall, bench, glass, liquid shading, light bands or mercury sheen, submerged tint, cube shading, rod, open-headed v arrow). The physics (buoy, update, advance, settle), simState, the adapter and diagram() are unchanged.
- In Playwright (1280 px), settled values: pine in water 45,0 % with Fn = G = 4,41 N; steel in mercury 57,6 % with Fn = G = 76,5 N; aluminium in water on the bottom with N = 16,7 N and ΣF = 0. In the captures the drawn waterline cuts the cube at 44 % and 57 %, and the submerged tint covers only the part below the surface.
- One script recomputed all 41 lesson-answers.py values with my own formulas, and all agree. The inquiry's numbers are also right: 4,91 N at 5 cm, 133 N for a cube fully in mercury, 9,81 kPa/m, 10,0 N in sea water, 89,9 %.
- Worked example (0,640; 6,40 cm), siirto (288 kg; mistakes 300 and 12), check-2 (0,320 dm³; mistakes 0,500 and 0,180) and check-3 (2,65, 0,981 and 1,67 N): each is solved symbolically first, rounded to the data's figures and given a real reasonableness check.
- Figures to scale: in `ydin` the ratio Fn/G is 0,369, 1 and 1,67, and the floating cube is 60 % under; `kaava` is 60 %, `esimerkki-tulos` 0,640.
- check-1: exactly one option is correct; each distractor has one error, and its feedback names it. malli-lanka gives T + Fn = G.
- Experiments: each locks everything but its varied parameter. Every measured key is in simState, and the exp-1 cube is fully submerged at 15 cm.
- The sim's limits are stated in its boxes: model drag, a wide tank, no co-moving water, no air buoyancy.
- Air buoyancy on a person (0,886 N against 687 N) and the ceiling balloon (Fn = G + N, N down) are right.
- `reviews.py hash fy4-17` gave 9cb0de34f923201f at the start and at the end.
