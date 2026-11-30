VERDICT: FAIL
CONTENT-HASH: de6d73c8304d28c4

## Blocking
- **A, solutions.md fy8-s3 Yleisiä virheitä (new line):** "pisteistä $r = 2{,}0\,\text{cm}$ ja $3{,}0\,\text{cm}$ tulee $d \approx 2{,}4\,\text{cm}$" is wrong. From the task data, $\tfrac{1}{\sqrt{R}} = 1{,}818$ and $2{,}368 \cdot 10^{-2}\,\sqrt{\text{min}}$ give slope $0{,}550$ and $d = 1{,}31\,\text{cm}$. $\sqrt{R_2/R_3} = \tfrac{3+d}{2+d}$ gives the same $1{,}31\,\text{cm}$, so these two points happen to land on the right answer. Neighbouring pairs give $d$ from −0,85 (8–10 cm) to 3,37 cm (14–20 cm); 5–6 cm gives 2,34. Use a pair that shows the point, e.g. "pisteistä $r = 8{,}0\,\text{cm}$ ja $10{,}0\,\text{cm}$ tulee jopa negatiivinen $d \approx -0{,}9\,\text{cm}$" or "$5{,}0$ ja $6{,}0\,\text{cm}$: $d \approx 2{,}3\,\text{cm}$". The same line is in en and fi-easy.

## Polish
- s3 b: `graph_read` asks for points read from the fitted line, but Hyväksytään myös accepts $d$ from $\sqrt{R_{r_1}/R_{r_2}}$ of two distant data points. With 2,0 and 20 cm that gives $1{,}27\,\text{cm}$, so it is fine. Add "tai kahdesta kaukaisesta mittauspisteestä (Hyväksytään myös)" to the criterion so the two say the same.
- Carried from earlier rounds: also mark $(2{,}0;\ 1{,}86)$ in the s3 b figure; say that s3 d's $36\,\text{cm}$ is extrapolated; s5 d criteria 3 and 4 overlap; s2 c "satoja miljoonia kilogrammoja": the actual figure is $1{,}8 \cdot 10^{8}\,\text{kg}$.

## Checked
- The hash was de6d73c8304d28c4 at the start and at the end. Full review. Since the last PASS (2eca79ed0e1b7452), commit b45c3420cc changed only the s3 b `graph_read` detail and added one Yleisiä virheitä line.
- The new `graph_read` detail is right: it reads the intercept from the fitted line at the ends of the range. My least-squares fit gives $1{,}861$ and $11{,}98$ at 2 and 20 cm and $d = 1{,}31\,\text{cm}$. The solution's points ($1{,}86$; $12{,}0$) give $k = 5{,}63 \cdot 10^{-3}$, $d = 1{,}30\,\text{cm}$ and $K = 3{,}15 \cdot 10^{4}$.
- One script recomputed every number from the task data with my own formulas:
  - s1: 2,223 and 1,968 eV; 295,9 nm; 1193; 1107 nm; 0,827 eV; 558,6 and 629,4 nm.
  - s2: $\Delta m = 0{,}006005\,\text{u}$, 5,594 MeV, $A = 2{,}232 \cdot 10^{15}\,\text{Bq}$, 3,523 kg, 83,3 %, 0,568 W/g, 1791 W, 98,5 W, 0,160, $5{,}10 \cdot 10^{7}$, 0,566 mSv (0,556 mSv with $E_\alpha$).
  - s3: R, $Rr^2$ and $1/\sqrt{R}$ tables, 36,2 cm, 0,23 and 0,27 µSv/h, 13,5–14 %, 1,8 %, 6 %.
  - s4: 0,782 MeV, 7,16, 0,8575, 136 s, 0,735, 271,5 s.
  - s5: 7,165, 1,364, 3,67 %, 1:26,2, 3,49 a, $4{,}73 \cdot 10^{17}\,\text{J}$, $1{,}48 \cdot 10^{28}$ fissions, 5,77 t, 82 988 half-lives.
  - All agree with answers.py and the text.
- Physics, scope, units, rounding reasons, rubric sums (practice.py check OK), the other methods accepted and the data sources are as in the previous PASS, apart from the finding above.
