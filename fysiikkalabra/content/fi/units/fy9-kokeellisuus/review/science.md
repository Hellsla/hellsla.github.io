VERDICT: PASS
CONTENT-HASH: efcef7f15fcf1daa

Full review, round 2: the unit texts, inquiry.json, teacher.md and the Sovella set (s1–s10, solutions, answers.py, figures.py).

## Blocking
None. All four round-1 findings are fixed:
- s9 c no longer accepts 22 %, and Yleisiä virheitä now calls it a mistake.
- s9 gives R = 2,3 Ω and R_s = 1,8 Ω to two significant figures. The Järkevyys sentence is correct.
- s6 c gives μ₀ ≥ 0,43, with the upward rounding of a lower limit explained.
- s10 c accepts the extreme-value method (2,4 % and 0,31 %).

## Polish
- **s4 b:** the answer tolerance (9,84 ± 2 %, so 9,64–10,04) is narrower than *Hyväksytään myös* (g = 9,6–10,1 m/s²). The check would mark accepted answers wrong.
- **s9 b:** the same mismatch. R = 2,3 ± 3 % gives 2,23–2,37 Ω, but 2,2–2,4 Ω is accepted.
- **s9 d mallivastaus:** "Tulos $R_\text{s} = 2{,}3\,\Omega$" should say R. The b result is the apparent resistance, and c sets R_s = 1,8 Ω.
- **s10 a:** "epävarmuus on noin ±0,06". Moving every angle by ±0,5° gives 1,37–1,54, which is about ±0,08.
- **Significant-figure reasons:** two of them do not follow from the data. In s10 c, a one-digit Δα does not justify two figures. In the inquiry task `lampotilan-nousu`, a one-digit 0,2 K does not justify two figures in the time. The answers themselves are fine.

## Checked
- I wrote one script that recomputes every number from the task data, independently of answers.py. All values match answers.py and the texts:
  - s2: 160 s; the expected slope 0,125 K/s.
  - s3: g = 9,695 m/s², range 8,923–10,67, Δg 0,872.
  - s4: least-squares fit k 4,020, b 0,103. The two read points lie on the line, g 9,84, d 4,98 cm. Row g is 8,87 to 9,60; the ±0,1 slopes give 10,09 and 9,60.
  - s5: ρ 2677 kg/m³, Δρ 78 kg/m³.
  - s6: origin fit 0,1205; a 4,17 m/s²; μ₀ ≥ 0,4247; 10,25 %; true a 3,78 m/s², true μ₀ 0,385.
  - s7: the fy4-6/mittaus data give ratios with mean 0,2152 ± 0,005; the fit intercept is 0,01 N; c gives 0,24, 0,21 and 14 %.
  - s8: fitted to the fy7-3/coil-fit data; the read points lie on the line, n 1963 /m, I 4,86 A, zero-reading shares 3,1 % and 0,65 %.
  - s9: the readings follow U = E − (r + R_A)I; 3,62 V.
  - s10: the 2° zero offset correctly raises both readings. Results 1,451; 30,9°; 2,40 % and 0,318 %; 1,478; 2,6 % and 0,8 %.
- Inquiry: the spring table with its 1,0 cm offset and 8,85 cm misreading; k 25,1 N/m without row 4. Also checked: 2,29 %, 24,67 N/m, −275,1 °C and the two mistake values, 14 m, 209,5 s, the glass n values wrong and right, and check-2 (0,238).
- Unit text:
  - The water example gives 4762, 4663 and 4839 J/(kg·K), mean 4755 ± 88, and 13 %. The heat loss is 15,84 kJ, so 12 % is lost.
  - An open-cup model with h = 0,73 W/K reproduces 18,9 K and the per-minute rises 4,2…3,4. The improved method reproduces 21,4 K and 4205 J/(kg·K).
  - The crate: 196, 40,0, 69,3 and 156 N. The oil fit: 0,909 g/cm³ and 52,2 g.
- Every choice has exactly one correct option, and its distractor feedback is physically right. The rubric points add up in every part.
- Data are labelled invented or simulated. The scope is FY1–FY8. The measurement guardrails are followed (half the range, todennäköisesti, outliers, lines through the origin), and so are the lepokitka/lähtökitka terms and the sisäenergia wording.
