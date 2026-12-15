VERDICT: PASS
CONTENT-HASH: 3cad84f80b87dae3

## Blocking

## Polish
- lesson.md:175 (`ydin`, *uppoaa* column): the moving aluminium cube has a long v arrow but no drag is drawn, and the caption states no condition. Add "heti vapautuksen jälkeen" or shorten v (carried over).
- lesson.md:153 (hero iceberg): about 78 % of it is drawn below the surface, but the exit ticket says about 90 %. Draw about 90 % below if the proportion matters (carried over).
- sim.js:1266: before *Käynnistä*, a free cube shows a nonzero ΣF (steel at 0 cm: −76,52 N) together with *levossa*. A word such as "ennen vapautusta" would remove the doubt.
- lesson.md:173: "Kappaleen liike riippuu siitä, kumpi voimista on suurempi" comes right after the sentence that names a thread and the bottom. Adding "vapaasti" would make the case explicit.

## Checked
- The change since the last PASS is only figures.py's English label offsets. The Finnish SVGs, text, inquiry, sim and answers are identical.
- One script recomputed all 41 lesson-answers.py values with my own formulas, and all agree. The inquiry's numbers (4,41, 9,00, 26,5, 76,5, 9,81, 4,91, 10,0, 66,7 and 133 N; 45,0, 91,7, 57,6 and 89,9 %; 9,81 kPa/m) are right.
- Worked example, siirto (288 kg), check-2 (0,320 dm³; mistakes 0,500 and 0,180) and check-3 (2,65, 0,981 and 1,67 N): each is symbolic first, with correct sig figs and a real reasonableness check.
- Figures to scale: in `ydin`, Fn/G is 0,369, 1 and 1,67, and the floating cube is 60 % under. `kaava` is 60 %, `esimerkki-tulos` 0,640, and the example's arrows are equal.
- check-1: a is correct. b, c and d each have exactly one error, and their feedback is right. In malli-lanka the forces satisfy T + Fn = G and the body is fully under.
- Each experiment isolates its varied parameter. The keys G, Fn, Fp, FnS, VsS, fracS and NS are in simState, and the cube in exp-1 is fully submerged at 15 cm.
- Sim: buoyancy comes from the submerged volume. Drag, the wide tank, no added mass and no air buoyancy are stated, and the bottom normal force is G − Fn.
- Air buoyancy on a person is 0,886 N against 687 N. The ceiling balloon gives Fn = G + N with N pointing down.
- `reviews.py hash fy4-17` gave 3cad84f80b87dae3 at the start and at the end.
