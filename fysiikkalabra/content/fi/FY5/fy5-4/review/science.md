VERDICT: PASS
CONTENT-HASH: 0d071886b61840ef

## Blocking

## Polish
- lesson.md Järkevyys — wet asphalt μ0 ≈ 0,50 against the needed 0,51: the grip would just fail — say so instead of "rajoilla".
- inquiry.json pred-2 — "ajautuu ulkoreunan yli" is true clearly above the limit; just above it the sim's car stays on the asphalt — add "selvästi".

## Checked
- Full review; example 6000 N, μ0 0,5097 → 0,51 (rounded up as a lower limit), limit speed 19,8 m/s, siirto 15,3 m/s, check-2 148 N, check-3 0,765 N, koe 2 ratio 0,920.
- Sim code: a_n = v²/r, grip test m v²/r ≤ μ0mg; limits stated in the model box.
- Figures: every current picture rendered from the packet and lessons/FY5/fy5-4/figures.py (the shots are older than the last picture change): kaarre, esimerkki, nyppylä (N < G) and notko (N > G), a_n apart from the forces.
- virhe: F_kp is the only error, N + F_kp = G as the student meant; valitse-a–d: only a is right.
- Graph: 2,0, 8,0 and 4,0 m/s² to scale.
- Centrifugal force treated only as absent in an inertial frame.
- Hash the same at the start and the end.
