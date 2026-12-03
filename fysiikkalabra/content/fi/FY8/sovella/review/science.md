VERDICT: PASS
CONTENT-HASH: cc94f8cb8852a727

## Blocking

## Polish
- s3 b: the `graph_read` detail says the intercept is read "sovitetulta suoralta", but Hyväksytään myös also accepts $d$ from $\sqrt{R_{r_1}/R_{r_2}}$ of two distant data points (2,0 and 20 cm give $1{,}27\,\text{cm}$, inside the band). Add that route to the criterion so the two agree.
- Carried from earlier rounds: also mark $(2{,}0;\ 1{,}86)$ in the s3 b figure; say that s3 d's $36\,\text{cm}$ is extrapolated beyond the data; s5 d criteria 3 and 4 overlap; s2 c "satoja miljoonia kilogrammoja": the actual figure is $1{,}8 \cdot 10^{8}\,\text{kg}$.

## Checked
- The hash was cc94f8cb8852a727 at the start and at the end. Full review (round 2). The only content change since round 1 is the s3 Yleisiä virheitä line.
- **The round-1 finding is fixed.** From the task data, $1/\sqrt{R}$ is $3{,}609$ at 5,0 cm and $4{,}101 \cdot 10^{-2}\,\sqrt{\text{min}}$ at 6,0 cm. That gives slope $0{,}492$ per cm and $d = 3{,}609/0{,}492 - 5{,}0 = 2{,}34\,\text{cm}$, so "$d \approx 2{,}3\,\text{cm}$" is right. It is clearly off the fitted $1{,}31\,\text{cm}$, so the example makes its point. The other neighbouring pairs give 1,31, 1,07, 0,47, 2,11, −0,85, 1,68 and 3,37 cm.
- One script recomputed every number from the task data with my own formulas:
  - s1: 2,223 and 1,968 eV; 295,9 nm; 1193; 1107 nm; 0,827 eV.
  - s2: $\Delta m = 0{,}006005\,\text{u}$, 5,594 MeV, $2{,}232 \cdot 10^{15}\,\text{Bq}$, 3,523 kg, 4,231 kg, 83,3 %, 0,568 W/g, 1791 W, 98,5 W, 0,160, $5{,}10 \cdot 10^{7}$, 0,566 mSv (0,556 with $E_\alpha = 5{,}5\,\text{MeV}$).
  - s3: the $R$, $Rr^2$ and $1/\sqrt{R}$ tables. Least squares gives $d = 1{,}31$; the solution's line points give $1{,}30$; $K = 31\,506$; 36,2 cm; 0,23 and 0,27 µSv/h; 13,9 %; 6 %.
  - s4: 0,782 MeV, 7,16, 0,8575, 135,1 s, 0,735, 270,5 s, 14 % and 26 %.
  - s5: 7,165, 1,364, 3,67 %, 3,49 a, $4{,}73 \cdot 10^{17}\,\text{J}$, 5,77 t, 82 988 half-lives.
  - All agree with answers.py, the text and the tolerances.
- Physics, models and their conditions, scope (FY8), units, rounding reasons and the accepted methods are as in round 1. The rubric points add up (practice.py check OK, 84 points).
