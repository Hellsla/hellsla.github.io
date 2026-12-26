VERDICT: PASS
CONTENT-HASH: ecf07122d7f52b0f

## Blocking
None.

## Polish
None.

## Checked
- Delta review: only L2-03, L2-08 and L3-04 (the changed tasks) were judged with their solutions; the rest rests on the previous PASS. The packet lists the text changes without content, so they were read from git.
- L2-08: slope 0.275 kPa/°C, θ = 90.9 °C. The 7 % band is 84.5–97.3 °C, stated as 85–97 °C. It covers last-point readings 101–104.5 kPa (96.2–84.7 °C) and leaves out p ∝ θ (97.6 °C).
- L2-03: 75 − 27.5 = 47.5 kPa; the reading accuracy 2 kPa now agrees with L2-08.
- L3-04: mean of the forehead thermometer 36.4 °C, of the mouth thermometer 37.0 °C: 0.6 K lower. The new wording gives the sign of θ_mouth − θ_forehead correctly in task and solution.
- answers.py run: every key in exercises.json is inside its tolerance.
- Captures not opened (no figure changed). Hash the same at the start and the end.
