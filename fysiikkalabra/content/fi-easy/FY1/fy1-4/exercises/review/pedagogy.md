VERDICT: PASS
CONTENT-HASH: 850d3e8effd113c3

## Blocking
(none)

## Polish
- solutions.md (fy1-4-L2-09, Mallivastaus c)) — with T1 = 7,3 °C and k = 1,52 °C/h the model gives 7,3 + 1,52·4 = 13,4 °C at 10 h, not 13,3 °C. The difference from the measured 13,5 °C is 0,1 °C, so the conclusion stands. Fix: write "13,4 °C".
- exercises.json (fy1-4-L3-05) — the exercise no longer has an error-spotting step, so the level 3 demand is now the interval plus the comparison; fine, but the "hajonta noin ±0,2 m" in Järkevyys fits poorly, because the last point (6 s; 3,50 m) lies 0,4 m above the fitted line. Fix: write "noin ±0,2…0,4 m".
- exercises.json (fy1-4-L3-05) — "pisteiden kaistan läpi" is unfamiliar to S2 at first use. Fix: "kahden suoran väliin jäävän alueen läpi".

## Checked
- Hash at the start and the end is 850d3e8effd113c3.
- L2-02 now has a data table; the least-squares line (k = 0,79, b = 0,52 m) gives 6,87 m, so the answer 6,9 m and the readings (1,0 s; 1,3 m) and (6,0 s; 5,3 m) fit the data. The tolerance matches the 6,5–7,3 m range in the solution.
- L2-02 text says the line runs through the middle of the points and need not touch them; the solution repeats it (the misconception of a polyline or of a line through two points is repaired).
- L2-09 a) and b) now demand separate points and a line fitted by eye with two far-apart readings; the numbers 7,3 and 16,4 °C are on the least-squares line (7,29; 16,41). The answer 1,5 °C/h is consistent.
- L2-09 d) is still the model's validity range; the diagram precedes the formula.
- L3-05: both lines have points on both sides (checked point by point); k = 0,58 and 0,42, mean 0,50, Δk = 0,08, 16 % is correct and equals answers.py.
- L2-03 and the "epävarmuus" wording are consistent with fy1-3.
- Every changed solution keeps the order Annettu, Kysytty, Periaate, Kaava, Sijoitus, Vastaus, Järkevyys.
