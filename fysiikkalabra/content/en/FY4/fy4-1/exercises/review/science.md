VERDICT: PASS
CONTENT-HASH: e9b29d17de3a1dcb

## Blocking

## Polish

## Checked
- L2-05: my least-squares line through the table is x = 0.488 m + 0.605 m/s · t, 3.515 m at 5.0 s; the new point 3.52 m fits it better than 3.54 m. (3.52 − 0.49)/5.0 = 0.606, answer 0.61 m/s and its tolerance hold.
- L2-05, reasonableness: 0.49 + 0.605 · 2.0 = 1.70 m, against 1.67 m in the table; right.
- L3-02: they meet at 50 m; Eeva starts 40 m away and the halfway point is 45 m away from her, so the reworded sentence is true.
- L2-08: distance 12 + 0 + 8 = 20 m, average speed 2.0 m/s, displacement/time 0.40 m/s; the figure's corners are at (0; 4), (4; 16), (6; 16), (10; 8), on grid crossings by its code. The reason for two figures holds.
- Symbol v_speed is used the same way in both average-speed solutions; no old v_sp is left.
- answers.py run: L2-05 0.61, L2-08 2.0, L3-02 50.0 agree. Captures not opened (text change).
- Only the diff and the tasks it touches were judged; the rest stands on the previous PASS. Hash the same at the start and the end.
