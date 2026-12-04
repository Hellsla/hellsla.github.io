VERDICT: FAIL
CONTENT-HASH: 74c4030f703fd4e8

Full review, round 1: the unit texts and the Sovella set.

## Blocking
- **[A] s9 c, Hyväksytään myös** accepts "virheeksi 22 %". The task asks for the error relative to $R_\text{s}$ (27,8 %), the rubric asks for $R_\text{A}/R_\text{s}$, and Yleisiä virheitä calls 22 % a mistake. Delete the bullet.
- **[A] s9 b/c significant figures.** The criterion and the solution say $R = 2{,}30\,\Omega$ has three figures "koska lukemat ovat kolminumeroisia". But $\Delta U = 0{,}92\,\text{V}$ and $\Delta I = 0{,}40\,\text{A}$ have two, so $R \approx 2{,}3\,\Omega$ and $R_\text{s} \approx 1{,}8\,\Omega$, as the answers already store. $E = 4{,}52\,\text{V}$ is right. In c Järkevyys, "yhtä pieni kuin mittarin" is false (1,8 vs 0,50 Ω).
- **[A] s6 c:** $\mu_0 \ge 0{,}42$, but $a/g = 0{,}4247$. An "at least" limit rounds up (P7), so $\mu_0 \ge 0{,}43$.
- **[B] s10 c:** the criterion requires $\Delta(\sin\alpha) \approx \cos\alpha\,\Delta\alpha$, a derivative the task does not give. Also accept the extreme-value method ($\sin 20{,}5^\circ - \sin 20^\circ$ gives 2,4 % and 0,31 %).

## Polish
- inquiry `tehtavat` says "Kahdeksan" tasks, but there are ten. teacher.md says "kolme" home tasks, but six are listed.
- `asetelma` aria-label says "eristetyssä kupissa", but the text and the drawing show an open cup.
- `voimakuvio` aria-label says F_liike starts "keskipisteestä", but the arrow is drawn from the front face.
- s10 a "kolmen merkitsevän numeron": n is about ±0,06.

## Checked
- My own script recomputed every number from the task data. All match answers.py: s2–s10 (s4 fit k 4,020, b 0,103; s6 origin fit 0,1205; s7 residuals ≤ 0,09 N; s8 against the fy7-3 data; s10's +2° offset), the inquiry numerics, mistakes and spring table, the water example (4755 ± 88, 13 %, 12 % leak), the crate forces and the oil fit (0,909; 52,2 g).
- Every choice has exactly one correct option, with right feedback. Force diagrams and the wrong= errors are right. Points add up. Data is labelled invented or simulated. Scope is FY1–FY8. The measurement guardrails and the sisäenergia wording are followed.
