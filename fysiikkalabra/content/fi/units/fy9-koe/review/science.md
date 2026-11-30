VERDICT: FAIL
CONTENT-HASH: 99a4776cf53e47e8

## Blocking
- **B, inquiry.json check-1 (correct option).** The table gives "jousen venymä eri kuormilla", and the correct option says "jousivakio on suoran kulmakerroin". That holds only when the force is on the vertical axis and the extension on the horizontal one. A student who puts the varied load on the horizontal axis gets $\tfrac{1}{k}$, and with the load as a mass, $\tfrac{g}{k}$. The unit teaches elsewhere that the slope's meaning depends on the axes (the Kuvaajat section; s2's swapped axes in Hyväksytään myös), so the option contradicts it. The fix is a few words, for example "Pisteet $(x, F)$-kuvaajaan, …, ja jousivakio on suoran kulmakerroin" or "jousivakio saadaan suoran kulmakertoimesta". The feedback can stay as it is.

## Polish
- s1 Hyväksytään myös (still there from rounds 1–2): it accepts $214\,\text{W}$ when the precision is justified by the a-part result. The limiting value is $18\,\text{N}$, so that reason is wrong, and the rubric detail asks for $210\,\text{W}$ with two figures. s3's $1{,}45\,\text{W}$ justified by $15{,}0\,\text{K}$ is a milder case of the same problem.
- s3 c: "kuten … ajassa $6{,}0\,\text{h}$". The task sets the time span ("kuuden tunnin kuluttua"), so it is exact (NOTES §2). The mass $0{,}50\,\text{kg}$ alone gives the two figures, and the result does not change.

## Checked
One script recomputed 72 numbers with my own formulas, and all agree within the stated rounding:
- the time plan ($360\,\text{min}$)
- the worked example ($4{,}73\,\text{kWh}$, $2{,}4\,\text{h}$ at $2\,\text{kW}$)
- the slope figure, from the pixel scale ($0{,}62\,\text{m/s}$ through $(1{,}0;\ 1{,}02)$ and $(5{,}0;\ 3{,}50)$)
- the hook and Tutki ($71\,\text{N}$; B's $7{,}1\,\text{N}$ gives $0{,}11\,\text{m/s}^2$)
- pred-3 and pred-6
- every number item of the review test, every mistake value included ($2251\,\text{kJ}$, $357{,}7\,\text{kPa}$, $11{,}57\,\text{m/s}$, $58{,}75^\circ$, $91{,}2$ and $364{,}7\,\text{nm}$, and the rest)
- check-2
- s1 a–e ($36{,}2\,\text{kJ}$, $134\,\text{W}$, $210\,\text{W}$, $260\,\text{kJ}$, $12\,\%$ or about 8 climbs, $320\,\text{kJ}$ at $18\,\%$)
- s2: least-squares fit $2{,}49\,\Omega/\text{m}$ and $0{,}41\,\Omega$; line values $0{,}91$ and $2{,}90\,\Omega$; $\rho = 4{,}89\cdot 10^{-7}\,\Omega\cdot\text{m}$; single-point $8{,}9\cdot 10^{-7}$; copper $0{,}017$–$0{,}10\,\Omega$; the solution graph's line, from its pixels
- s3 c ($1{,}5\,\text{W}$; the mug at about $50\,\text{W}$)
- s4 b ($86\,\%$, $97\,\text{s}$, the meter step $1{,}9\,\%$)

answers.py and `practice.py check` agree (61 points: 15, 16, 14 and 16; every part's criteria add up).

Also checked:
- each law's stated conditions ($a = 2s/t^2$, $Q = cm\Delta T$, $p \propto T$ for a thin gas, momentum in a short collision, energy conservation without friction)
- the guardrail wording: interaction energy during melting, net transfer, internal energy, food efficiency, "ei voida osoittaa ≠ ei ole"
- systematic and random errors (testi-1, s2 d, s4 c)
- every choice item: exactly one option correct, and each distractor's feedback right
- s2's axis convention after the $(R, L)$ edit, which is consistent with the $(t, x)$ and $(m, \eta)$ usage
- the significant figures and their reasons
- the FY1–FY8 scope
- each rubric criterion asks only for what its task gives

Hash 99a4776cf53e47e8 at start and end.
