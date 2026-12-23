VERDICT: PASS
CONTENT-HASH: ec497d50cf044e18

## Blocking
None.

## Polish
- lesson.md (Malusin laki) — the decrease slows down again after 45°, as the graph and the conclusion's model answer (12,5 / 25 / 12,5 percentage points) show. NYT: "Kuvaajasta näkyy, että intensiteetti pienenee aluksi hitaasti ja vasta sitten nopeammin." -> UUSI: "Kuvaajasta näkyy, että intensiteetti pienenee aluksi hitaasti, nopeimmin $45^\circ$:n kohdalla ja lähellä $90^\circ$:ta taas hitaasti."

## Checked
- Read in full: lesson.md, inquiry.json, exit-ticket.json, lesson-answers.py, sim-spec.md, assets/sims/fy7/fy7-15/sim.js. Also meta.json in full; figures.json only in part (long alt texts cut at 900 characters).
- Computed myself: cos² at 30, 45, 60, 90°; two polarisers at 0–90° and three at 0–90°; Brewster 53,1° and 56,3°, refraction 36,9°; worked example 281,8 W/m²; malus-koe with its three mistakes; sovitus by least squares from the table (360,7 lx, 14,6 lx, ΔA 2,4 lx); siirto 2,128 m with both mistakes; tarkistus-2 2,066 mW with its three mistakes.
- By hand only: pysahdy answers (300 and 50 W/m²), virhe (25 W/m²), tarkistus-3 (12,5 %).
- Simulation: code implements halving, then Malus between successive axes, amplitude proportional to √I. simState on the page matches my values at 13 settings, covering all three experiments; the limits (ideal polarisers, not to scale, model values) are stated.
- Scope: Malus and Brewster are marked syventävä; the core path is qualitative.
- Assessment: one correct option each; 3D glasses at 90° and 45°, tilted sunglasses, tinted versus polarised lens and the crossed third film are right.
- Figures viewed: polariser, sheets, polarisaattorit (vector lengths follow cos 30° and cos 60°), glare, components, graph, brewster, fit, four options, scene. The hero was partly covered in the capture.
- Not judged: the exercise set and its figures.
