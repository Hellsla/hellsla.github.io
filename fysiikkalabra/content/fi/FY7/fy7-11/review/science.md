VERDICT: FAIL
CONTENT-HASH: 87b6168618e5da7a

## Blocking
- exit-ticket.json:7–8 — **B.** The question asks whether "sateenkaari" is seen with the Sun at $50^\circ$, and the answer is "Ei näy … Sateenkaari näkyy maan pinnalta vain, kun aurinko on alle $42^\circ$:n korkeudella". That holds only for the primary bow. The lesson's own *Sivukaari* section gives $50$–$54^\circ$ (recomputed $50{,}5$–$53{,}5^\circ$), so the top of the secondary bow would be up to about $3{,}5^\circ$ above the horizon. A student who reasons correctly from the lesson is marked wrong. Fix: write "pääsateenkaari" in the question ("Näkyykö … pääsateenkaari?") and in the last sentence of the answer, as the Tiivistelmä already does.

## Polish
- lesson.md:75 — "koko kaari jää horisontin alapuolelle" has the same limit, though the context is the primary bow: "koko pääkaari".
- inquiry.json:104 (`model`) — the flint fit uses 486–656 nm, so its violet index is extrapolated: $1{,}6499$, while SCHOTT F2 gives $1{,}6506$ (difference $3{,}9^\circ$ against $4{,}0^\circ$). Fit through 405 nm as for the other materials, or say that the flint violet value is approximate.

## Checked
- Index table and n-graph points against the published dispersion formulas of N-BK7 and water: all agree to the digits given.
- Worked example $34{,}88^\circ$, $34{,}47^\circ$, $0{,}41^\circ$; crown glass speeds 198 000 and 196 000 km/s.
- Rainbow by scanning the angle of incidence: primary $42{,}3^\circ$ and $40{,}6^\circ$, secondary $50{,}5^\circ$ and $53{,}5^\circ$; maximum at $59{,}5^\circ$; theta graph values agree.
- Koe 1 differences $0{,}53$, $0{,}70$, $0{,}94$, $1{,}40$, $4{,}45^\circ$; Koe 2 minimum $38{,}4^\circ$ near $49^\circ$; each setup varies one parameter only.
- Pool task 25,4 mm and its three mistake values; speed difference 1946 km/s and its mistakes.
- Simulation run in the browser at 837 settings (three materials): deviations and total reflection agree with my own formulas everywhere.
- Figures: ray order in the prism and drop, normals and angles, the parallel sunlight and missed colours in the observer figure, the reversed secondary bow and darker band in the hero.
- Every choice task has exactly one correct option; feedback physics is right.
- Mechanism of dispersion, constant frequency at the boundary and the prism equations with their condition are right; scope is inside FY7.
- Hash the same at the start and the end.
