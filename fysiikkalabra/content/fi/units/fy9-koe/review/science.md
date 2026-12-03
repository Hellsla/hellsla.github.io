VERDICT: PASS
CONTENT-HASH: 6f4d8ae492919d00

## Blocking
None.

## Polish
- Koe, "Kokeen rakenne ja pisteytys": "15, 20 tai 30 pistettä" is the general reaaliaine rule, but the physics structure listed under it has no 30-point task (20 + 4 · 15 + 2 · 20 = 120). The hedge keeps this from being wrong. (6)
- Carried over, no change: in s1, Hyväksytään myös says the precision of $214\,\text{W}$ follows from the a-part, but the limiting value is $18\,\text{N}$. In s3 c, the $6{,}0\,\text{h}$ is a span the task sets and is exact. Two figures still follow from $0{,}50\,\text{kg}$.

## Checked
This was a full review in round 2. Since 586e4bf799647a02, three sentences in unit.md changed. I checked them and re-read the whole packet.

The changed sentences:
- "Parempi": the conditions are now stated (no air resistance, release from rest). The mass cancels in $\tfrac{1}{2}mv^2 = mgh$, and "nopeus riippuu vain pudotuskorkeudesta" is right under these conditions. This closes my earlier type C remark. (2)
- "Heikko": "ei kerro, mistä nopeus riippuu" is a fair criticism of the weak answer and leaves no wrong picture.
- Free-fall experiment: with a release from rest, $h = \tfrac{1}{2}gt^2$ holds, a plot of $h$ against $t^2$ is a straight line, and its slope is $\tfrac{1}{2}g$. This now matches "Ratkaise ensin symboleilla", which states $v_0 = 0$ and constant $a$. (2, 6)

Recomputation: one script with my own formulas, every value side by side with the text. All of them agree within their rounding:
- Drop: $9{,}90\,\text{m/s}$, about $36\,\text{km/h}$.
- Bath: $4{,}7254\,\text{kWh}$.
- Slope figure: $0{,}62\,\text{m/s}$.
- Scooter: $71\,\text{N}$, and B's $7{,}1\,\text{N}$ gives $a = 0{,}11\,\text{m/s}^2$.
- Every review-test numeric answer and every listed mistake value. Some examples: testi-7 $458{,}8\,\text{kJ}$ (mistakes 534, 2251); testi-8 $277{,}4\,\text{kPa}$ (mistakes −236, 357,7); testi-12 $8{,}93\,\text{m/s}$ (11,57 from the energy error); testi-19 $28{,}9^\circ$ (mistakes 58,75, 30,08); testi-24 $656\,\text{nm}$ (mistakes 91,2, 364,7); check-2 $0{,}44\,\text{m/s}^2$.
- Sovella s1: $36{,}2\,\text{kJ}$, $134\,\text{W}$, $214\,\text{W}$, $263\,\text{kJ}$, $12\,\%$, and $321\,\text{kJ}$ at $\eta = 18\,\%$.
- Sovella s2: least-squares fit $k = 2{,}490\,\Omega/\text{m}$, $b = 0{,}409\,\Omega$; $\rho = 4{,}89 \cdot 10^{-7}\,\Omega\,\text{m}$; the single point gives $8{,}9 \cdot 10^{-7}\,\Omega\,\text{m}$; copper wire $0{,}017$–$0{,}10\,\Omega$.
- Sovella s3: $1{,}45\,\text{W}$.
- Sovella s4: $86{,}2\,\%$; $97\,\text{s}$ at $2{,}0\,\text{kW}$; the meter step is $1{,}9\,\%$ of the reading.
- answers.py prints the same values.
- Rubric points per part add up to each part's points: 15 + 16 + 14 + 16 = 61.

Assessment: each choice question has exactly one correct option, and the feedback on every distractor is right. The guardrail wording holds: energy "muuttuu sisäenergiaksi", and nothing turns "lämmöksi". No later-course physics is used.

Unit hash 6f4d8ae492919d00 (`units.py hash fy9-koe`) at start and end.
