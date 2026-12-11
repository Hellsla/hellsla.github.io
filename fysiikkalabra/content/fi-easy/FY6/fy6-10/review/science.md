VERDICT: PASS
CONTENT-HASH: c32c084cfaf7d399

## Blocking

## Polish
- content/fi-easy/FY6/fy6-10/inquiry.json (koe-2 conclusion `model`): carried from the previous report. With two positive charges the lines do not end on a charge; they run off the screen. Adding "kun toinen varaus oli negatiivinen" before "Ne päättyivät negatiiviseen varaukseen" would match what the student sees in both cases. Optional.

## Checked
- inquiry.json:56–78: the only change adds one figure to each of the four ennuste-1 options and sets `"layout": "figures"`. No option text, `correct` flag or feedback changed. Exactly one option is still correct (the force falls to a quarter).
- Recomputed with k = 8,988·10⁹ N·m²/C² and q = 20 nC: F(3,0 cm) = 3,99 mN, F(6,0 cm) = 0,999 mN, F(12 cm) = 0,250 mN. These match the unchanged feedback.
- figures.py `_opt_dist`: the drawing is to scale, as the alt text says. The centre spacing is 100 px for 3,0 cm and 200 px for 6,0 cm. The arrow lengths are 0,50 L, 0,25 L, 1,0 L and 0,90 L, and each matches its option's claim. The correct option's figure is the 1/r² value (0,25 L).
- Force diagram (fig-2 and fig-3 captures): both balls are positive, and both forces point away from the other ball (repulsion). The two forces on the balls are equal and opposite (a third-law pair), drawn in red as force. Velocity and acceleration are not drawn. The reference row is grey with $\overline{F}_0$, and the vector notation uses an overline.
- Each distractor's figure shows only the error its option names (halving, no change, a small decrease). It adds no other error.
- The rest of the lesson is as I passed it at 285332b7d71bd88f. The hash was c32c084cfaf7d399 (`--lang fi-easy`) at both the start and the end.
