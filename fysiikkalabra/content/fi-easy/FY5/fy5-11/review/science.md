VERDICT: PASS
CONTENT-HASH: f4f0fbce270d5b61

## Blocking

## Polish
- lessons/FY5/fy5-11/lesson-answers.py:50 — the comment says obstacle "30 %" for b = 8,0 cm; the script and sim give 32,6 % (my Kirchhoff integral 32,5 %). No student text uses it. — write 33 %.
- lesson.md:30 — "eikä mikään vedä sitä alas" (free end): the rope's tension does pull the ring back down. The point is that no fixing holds the end at zero. — "eikä mikään kiinnitys pidä sitä paikallaan" (C level).
- lesson.md:56 — "b < λ → puoliympyränä koko alueelle": by the sim's half-amplitude measure θ = 90° only for b ≲ 0,6λ. "selvästi kapeampi" covers it; keep "selvästi" everywhere.

## Checked
- Recomputed in one script with my own formulas: kertaus 20 m (distractors 1,25 and 0,050), ennuste-1 60°, Esimerkki 50/50/40°, siirto 55° (total turn 180°), tarkistus-2 1,5 (mistakes 150 and 0,00135), exit 65°. All match.
- Continuous slit, sin θ = 0,603λ/b: 8,7°, 17,6°, 37,1° and 90°, and 23,7° at b/λ = 1,5. These agree with the sim's λ/8 sum (8,7, 17,6, 37,4, 90, 23,8).
- The 2D Kirchhoff normalisation reproduces the plane wave. Babinet obstacle: 84 % behind a narrow obstacle, 13 % behind a 30 cm one.
- Rope image pulse: fixed end −3,0 cm and y_end = 0; free end +3,0 cm with the end swinging to 6,0 cm. yh is read only after the incident pulse has gone.
- Wall mode: the crests are continuous at the wall, the wavelet radii are right, β = α. The Huygens congruence proof is valid.
- Experiments isolate their parameter, simState gives every measured key, and the slider ranges cover the requested values.
- Exactly one correct option everywhere. Every distractor's feedback is right.
- The model and calc boxes and the photo caption state the limits: no damping, uniform depth, no reflection from the barrier, model values.
- Scope is inside the FY5 täsmennys.
