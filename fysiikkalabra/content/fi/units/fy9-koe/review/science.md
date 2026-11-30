VERDICT: PASS
CONTENT-HASH: a7a4cf2fd060c9aa

## Blocking
- None. The round-1 item (s2 a, constantan and Joule heating) is fixed. The task now asks why constantan was chosen over copper. The model answer, the hints and both rubric details give the right reasons. Constantan's resistivity is about 30 times copper's ($4{,}9\cdot 10^{-7}$ against $1{,}7\cdot 10^{-8}\,\Omega\cdot\text{m}$), so it gives a few ohms against $0{,}02$–$0{,}1\,\Omega$ for copper, well above the contact resistance and the meters' resolution. Its resistivity also changes very little with temperature.

## Polish
- s1 Hyväksytään myös (not changed since round 1): it accepts $214\,\text{W}$ "jos tarkkuutta perustellaan a-kohdan tuloksella". The limiting value is $18\,\text{N}$, so that reason is wrong, and calling it a justification contradicts the rubric detail ($210\,\text{W}$, two figures). Accept the extra figure as tolerated instead. s3 c ($1{,}45\,\text{W}$ justified by $15{,}0\,\text{K}$) has the same problem in a milder form.
- s2 `links.math` and `skills` name fy5-9 (*Jousivärähtelijä ja heiluri*), which has nothing to do with this task. fy1-4 or fy6-3 would fit.

## Checked
One script recomputed every number with my own formulas and compared each with the texts and with answers.py, and all agree:
- the worked example ($4{,}73\,\text{kWh}$)
- the hook and the interpret task ($71\,\text{N}$; B's $7{,}1\,\text{N}$ gives $0{,}11\,\text{m/s}^2$)
- the time plan ($310 + 50 = 360\,\text{min}$)
- the slope figure's pixel scale ($0{,}62\,\text{m/s}$, points $(1{,}0;\ 1{,}02)$ and $(5{,}0;\ 3{,}50)$)
- pred 1–6
- all 24 review-test items, every mistake value included (91,2 nm and 364,7 nm, 58,75° and 30,08°, 11,57 m/s, 2251 kJ, and the rest)
- check-2
- s1 a–e ($36{,}2\,\text{kJ}$, $134\,\text{W}$, $210\,\text{W}$, $260\,\text{kJ}$, $12\,\%$)
- s2: least-squares fit $k = 2{,}49\,\tfrac{\Omega}{\text{m}}$, $b = 0{,}41\,\Omega$; line values $0{,}91$ and $2{,}90\,\Omega$; $A = 1{,}963\cdot 10^{-7}\,\text{m}^2$; $\rho = 4{,}89\cdot 10^{-7}$; the single-point value $8{,}9\cdot 10^{-7}\,\Omega\cdot\text{m}$
- s3 c ($1{,}5\,\text{W}$; the mug at about $50\,\text{W}$)
- s4 b ($86\,\%$, $97\,\text{s}$, the meter step about $2\,\%$)

The round-1 polish on s2 c (the $4{,}89$ substitution and the circular reasonableness check) is done.

Also checked:
- each law's stated conditions ($a = 2s/t^2$, $Q = cm\Delta T$, $p \propto T$ at constant $V$, momentum in a short collision, melting of a pure substance at constant pressure)
- the guardrail wording: internal energy instead of "lämmöksi", net transfer, bonds inside molecules, food energy
- the systematic and random errors in s2 d and s4 c
- every option and its feedback (exactly one option correct each time)
- the significant figures and their stated reasons
- the FY1–FY8 scope
- the rubric sums (s1 15, s2 16, s3 14, s4 16 points) and that each criterion asks only for what its task gives

The unit hash was a7a4cf2fd060c9aa at both the start and the end.
