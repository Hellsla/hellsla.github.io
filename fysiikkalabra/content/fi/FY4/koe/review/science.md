VERDICT: PASS
CONTENT-HASH: b565685129de9eed
## Blocking

## Polish
- solutions.md fy4-k7 c) Annettu gives $a = 600\,\text{m/s}^2$, Sijoitus uses $603\,\text{m/s}^2$; give $603$ in Annettu (carried over).
- solutions.md fy4-k7 d) Kaava: $F$ in "$W = -Fs$ … $F = ma$" is the total stopping force, while in c) $F$ is the helmet's force ($F - G = ma$); write $\Sigma F$ here (carried over).
- solutions.md fy4-k4 a): Periaate names the mekaniikan energiaperiaate and Kaava the työperiaate. Both hold here, but one name would be cleaner (carried over).
- solutions.md fy4-k7 c) Järkevyys "noin $60$ kertaa": $3063/49{,}1 \approx 62$. Fine as "noin" (C).

## Checked
- Full review, round 2 on hash b565685129de9eed. Since my last PASS (6e3dceaaae) the exam text has changed in only two places: the k3 model FBD became a webp image with the same labels, and the k6 e) frame times are now $0{,}523$/$0{,}457\,\text{s}$ (my earlier polish item). tasks.json, answers.py and figures.py did not change.
- I recomputed every number in one script with my own formulas, and all of them match: k1 f $120/196/392\,\text{N}$; k1 h $I = 6{,}0\,\text{N·s}$, $v = 14\,\text{m/s}$ (the distractors $28$, $14\,000$ and $2{,}6$ each come from the error named in the solution); k1 i $67/44/33\,\%$; k2 $a = 0{,}95$ (also $0{,}9517$ from a fit through the origin), $s = 76\,\text{m}$ (trapezoids on the raw data give $76{,}2$), $\Sigma F = 30{,}4\,\text{kN}$; k3 $3{,}92$, $5{,}0$, $2{,}94\,\text{m/s}^2$; k4 $\mu = 0{,}249$ with range $0{,}234$–$0{,}265$, and the relative uncertainties $2\,\%$ (speed) and $2{,}2\,\%$ (distance); k5 $0{,}60\,\text{m/s}$, $16{,}2\,\text{kJ}$, $27\,\text{kN}$ (the same from A's side); k6 $m = 70{,}0\,\text{kg}$, area $447{,}2\,\text{N·s}$, net $172{,}4\,\text{N·s}$, $v = 2{,}46\,\text{m/s}$ (Simpson's rule gives $2{,}52$, inside the tolerance), $h = 0{,}309$ / $0{,}294\,\text{m}$ with range $0{,}256$–$0{,}336\,\text{m}$, a $4{,}7\,\%$ difference, and a $1\,\%$ area error giving $2{,}6\,\%$ in $v$; k7 $5{,}42\,\text{m/s}$, $603\,\text{m/s}^2$, $3063\,\text{N}$; the half-sine area gives $5{,}44\,\text{m/s}$ and the stopping distance $2{,}44\,\text{cm}$, consistent with $2{,}4\,\text{cm}$; then $a_1 = 613$, $a_2 = 1472$, peak $2280\,\text{m/s}^2$ ($\pi/2$ scaling gives $2311$), margin $6{,}9\,\%$, and the $25\,\text{km/h}$ energy ratio is $1{,}64$.
- Osa 1: each item has exactly one correct option, and each distractor's reasoning is right (Newton's 3rd law pair, $N < G$ when decelerating upward, friction is static friction rather than its maximum, $v \propto \sqrt{h}$, an airbag lowers the average force and not the impulse).
- Figures (fig-1, 2, 3, 7 captures): the $(t,v)$ options A–D; FBD A is right and B, C, D each carry exactly their one stated error (invented $\overline{F}$, friction up the slope, vertical $\overline{N}$); the impulse triangle peaks at $1500\,\text{N}$ at $4\,\text{ms}$ and ends at $8\,\text{ms}$; the half-sine peaks at $950$ at $4{,}5\,\text{ms}$ and ends at $9{,}0\,\text{ms}$. All agree with the text.
- Physics wording: "sisäenergiaksi" is used, never "lämmöksi"; lepokitka/lähtökitka/liukukitka are used correctly; the k3 FBD has static friction forward and no motive force; every model states its conditions (no air resistance, a symmetric flight, unchanged pulse shape, $\mu$ independent of $N$).
- Scope: everything is within FY4's central contents. Each rubric part's points add up to its total, and the exam totals 70 p.
- The hash was b565685129de9eed at the start and at the end.
