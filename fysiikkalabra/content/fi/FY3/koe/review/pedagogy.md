VERDICT: PASS
CONTENT-HASH: 75ce231c53960aec

## Blocking
None.

## Polish
- k7 b Kaava: $Q_\text{iv}$ and $Q_1$ are used without being named in Annettu/Kysytty (ilmanvaihto ja käyttövesi; taloon annettu lämpö). One short naming would help a student learning from the solution.
- k7 e Kaava: $Q_1$ is again unnamed there; the three lines (pumppu, öljykattila, päästö) are clear but "päästökerroin" in the last row could be a symbol with its unit.
- k2 b: Sijoitus ends at $-273\,{}^\circ\text{C}$ and Vastaus says "noin $-270$"; the rounding reason is given, but a one-clause bridge ("pyöristetään kahteen merkitsevään") would remove the jump.
- k6 c Kaava: $k$ is introduced as the slope after $P = cm\,\Delta T/\Delta t$; fine, but naming $k$ before its use in the Kuvaajan lukeminen step would read more smoothly.

## Checked
- Earlier review: the Kaava step of every model answer in fy3-k2 to fy3-k7 starts from the basic law and derives the working form before any number; single-formula steps (k3 d, k5 a) are basic laws; no answer disclosed; practice.py check OK.
- Delta (task 88.4b, fy3-k5 d): solutions.md Sijoitus "≈ 51,8 m" with LaTeX unit intact; Vastaus "enintään noin 51 m"; tasks.json units_precision "h ≈ 51,8 m, enintään noin 51 m." Diff against the base branch and HEAD shows only these three lines in fi.
- 481 000/(947·9,81) = 51,78 m; rounding an "at most" limit down is correct (52 m gives 167 kPa < 169 kPa). No other mention of 52 m in the exam. Järkevyys (35 m + about 17 m = 52 m, 156 kPa) is still compatible as an estimate.
- practice.py check FY3/koe: OK in fi, en and fi-easy.
