VERDICT: PASS
CONTENT-HASH: 4a98a1966626f3d0
## Blocking

## Polish
- `inquiry.json` johtopäätöksen mallivastaus: "Kokeiden 1 ja 2 luvut ovat simulaation mallin arvoja" kannattaisi koskea kaikkia kolmea koetta, koska kysymys kysyy nyt luvuista yleisesti.

## Checked
Full review asked because sim.js changed. `git diff 9f879606ef` (previous PASS) shows one line in `assets/sims/fy1/fy1-6/sim.js`: the caption of ball A is drawn in [179, 84, 0] instead of [232, 118, 28]; no lesson file changed. Contrast on white rises from 3.0 to 5.0, level with ball B (4.9). In the 390 px capture (fi) the A stays orange, matches the ball and legend, and is told apart by its letter, not by colour alone. No effect on the learning path, activities or disclosure. The rest carries over from the previous report.
