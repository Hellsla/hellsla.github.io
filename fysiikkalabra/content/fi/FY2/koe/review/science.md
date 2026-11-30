VERDICT: PASS
CONTENT-HASH: 25c574449d0388fd

## Blocking

## Polish
- [Minor] fy2-k3 c): the `calculation` criterion still names the fuel energies "$76\,200\,\text{MJ}$ ja $72\,000\,\text{MJ}$", which the solution's Sijoitus does not show. The values are correct and both routes are valid. Carried.
- [Minor] fy2-k4: the uniform $\pm 20\,\text{kWh}$ on December's $15\,\text{kWh}$ allows a negative value. This does not matter for e). Carried.
- Carried, unchanged: in fy2-k7 c) the `math` criterion says $400\,\text{Wh}$, which Sijoitus does not show. fy2-k2 a) has a number in its Kaava row.
- [Minor] fy2-k4 e): in the new rows, $\Delta E$ names a difference between two months' production. In this course $\Delta E$ otherwise means the energy in $P = \Delta E/\Delta t$. The meaning is clear from the line before it ("Ero on"), so this is not an error.

## Checked
- Round 3, delta. The only content change since my round-2 PASS (bc0af0d3d2..HEAD, commit 3ccff1417d) is in solutions.md, fy2-k4 e) Mallivastaus. Nothing else changed in tasks.json, answers.py or figures.py. The other files in the diff are review reports.
- The new display rows use the same numbers, signs and units as before. I recomputed them from the task data (M4 in answers.py: June $880$, July $860$, September $440\,\text{kWh}$):
  - $880 - 860 = 20\,\text{kWh}$
  - $880 - 440 = 440\,\text{kWh}$
  - $440/40 = 11$, so "yli $10$ kertaa" is right.
  - The uncertainty bound $20 + 20 = 40\,\text{kWh}$ is unchanged.
  - These agree with the answers.py keys `k4-e-diff-jun-jul` (20, 40) and `k4-e-diff-jun-sep` (440, 40).
- The text around the rows still makes the same argument: the intervals $860\ldots900$ and $840\ldots880$ overlap, so the June–July difference cannot be called real, while the June–September difference is. The conclusion, Yleisiä virheitä and the rubric are consistent with it.
- practice.py check: OK. The hash was 25c574449d0388fd at the start and at the end.
