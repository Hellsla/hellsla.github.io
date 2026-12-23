VERDICT: PASS
CONTENT-HASH: d63514d2cc0ed4a9

## Blocking

## Polish
- lesson.md:37 — "every surface the object touches (normal force and friction)" can be read as friction at every surface; "(normal force and possibly friction)" would match the resting box and the ceiling balloon in the figure "suunnat", which have none.
- inquiry.json:123 — "dragging the tip of the arrow": in a push the grip is at the tail, because the arrow ends at the handle's corner; "the free end of the arrow" covers both.
- inquiry.json:29 — the review item says "sledge" where the rest of the lesson says "sled"; use one word.

## Checked
- Recomputed with own formulas: worked example 2.961 m/s², 71.83 N, T_y 45.9 N, 5.46 m/s² without friction.
- Recomputed exp-1 (F_y 50 N, N 146.2 N, F_x 86.6 N), the prediction feedback, spring balance 4.886 N (friction 1.73 N), fish 22.62 N, sign 51.22 N, check-3 52.0 N and 147.7 N, and every listed mistake value. All agree.
- Simulation run in the English preview at 0°, 30° and 60°, pull and push: N = 196.2, 146.2, 109.6 N and 196.2, 246.2, 282.8 N; a = 5.0, 4.33, 2.5 m/s²; vertical sum zero.
- Lift-off limit: N is at least 48 N at 150 N, 80°, 20 kg, as the model text says.
- Build mode: the check compares the set of forces, directions (10°) and order of lengths with the model; friction and "force of motion" are rightly rejected, since the model has no friction.
- The new tests extend the select count and add build-mode, uncapped-speed and hidden |F_y| checks; no physics assertion is loosened. Hiding |F_y| does not change `simState`.
- Experiments lock F, m and the situation, so only the angle varies.
- Each choice has exactly one correct option, and every distractor's feedback is right.
- Option figures, "virhe", the lift figures and the model diagram viewed: directions, relative lengths, points of action and single errors are right.
- The hero picture matches its new description, and the text and exit ticket agree with the theory.
