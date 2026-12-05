VERDICT: FAIL
CONTENT-HASH: c53608571cdc6603

## Blocking
- content/fi/FY1/fy1-5/exercises/exercises.json:279 (fy1-5-L2-09, option $10^{7}\,\text{s}$) — A: the feedback says the error is that the hours were converted to seconds twice. Converting twice gives $36\cdot3600\cdot3600\,\text{s} = 4{,}7\cdot10^{8}\,\text{s}$, which rounds to $10^{9}$, not $10^{7}$. $10^{7}$ comes from $36\cdot3600\cdot60\,\text{s} = 7{,}8\cdot10^{6}\,\text{s}$. — Name that error: "tunnit on muunnettu sekunneiksi ja tulos vielä kerrottu luvulla 60". Or change the option to $10^{9}\,\text{s}$.

## Polish
- exercises.json:270 (option $10^{4}\,\text{s}$) — the feedback names a speed (50 km/h) but no reasoning error. The likely error, taking 5 km/h as 5 m/s, gives $3{,}6\cdot10^{4}$ s, and with mantissa 3,6 that rounds to $10^{5}$. So that reason leads to the right option by chance. Consider a distractor that follows from a nameable error.
- exercises.json:299 — "$18\,\text{km/h}$, nopean pyöräilijän vauhtia": 18 km/h is an ordinary cycling pace. Write "pyöräilijän vauhtia".
- exercises.json (option $10^{3}$) — "muuntamatta oikein" is vague. Say "36 h kerrottu luvulla 60 (2160)".

## Checked
- Recomputed: $t = s/v = 180\,\text{km}/5\,\text{km/h} = 36\,\text{h} = 1{,}296\cdot10^{5}\,\text{s}$ → $10^{5}$. The extremes 4 and 6 km/h give $1{,}62\cdot10^{5}$ s and $1{,}08\cdot10^{5}$ s, both $10^{5}$ (R2). R1 holds. answers.py runs and its asserts hold.
- Distractor consequences: $10^{3}$ s ≈ 17 min, 648 km/h; $10^{4}$ ≈ 50 km/h, $1{,}3\cdot10^{4}$ s; $10^{7}$ s → 0,018 m/s. All right except the named cause above.
- Reasons: exactly one correct. The units argument $\text{km}^2/\text{h}$ is right. 5 km/h ≈ 1,4 m/s is right.
- The model $s = vt$ fits the lesson (constant speed, no breaks, stated in the task). Solved in symbols first.
- Diff L1-08, L1-09: only the units are now LaTeX.
- The hash was c53608571cdc6603 at the start and at the end.
