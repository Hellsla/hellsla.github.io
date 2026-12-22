VERDICT: PASS
CONTENT-HASH: 5e9de8d6c972eae2

## Blocking

## Polish
- inquiry.json exp-1 measure label "lähtökitka (N)" — the core path (exp-1 table) uses *lähtökitka* before it is named; it is defined only in the closed calc box and in optional pred-3 feedback (guardrail: name it "täysin kehittynyt lepokitka eli lähtökitka" where introduced) — add the definition once to exp-1's intro or to the Esimerkki's "Lepokitka on enintään $\mu_0 N$" sentence.
- inquiry.json pred-2 correct option — "ajautuu radan ulkoreunan yli" holds in the sim only clearly above the limit (at $20\,\text{m/s}$, $r = 50\,\text{m}$ the slide circle reaches only about $52\,\text{m}$ from the centre and the car stays on the asphalt); the intro's instruction to run at $25$ and $30\,\text{m/s}$ covers it, but "selvästi rajan yläpuolella" in the feedback would match sim-spec exactly.

## Checked
- One script recomputed every number in lesson-answers.py using my own formulas, and all of them agree: example $F_\mu = 6000\,\text{N}$, $\mu_0 \ge 0{,}5097 \to 0{,}51$ (a minimum, rounded up), $a_\text{n} = 5{,}0$; exp-1 $v_\text{max} = 19{,}81$ (an upper limit, rounded down to $19{,}8$; $71\,\text{km/h}$), mistakes 22,15 and 392,4; exp-2 ratio 0,920 for every mass; siirto 15,34 (mistakes 18,79 and 10,85, both with correct feedback); check-2 148,0 N (mistakes 47,12 and 294,3); check-3 $T = 0{,}765$, $G = 1{,}668\,\text{N}$; exit ticket factor 9.
- Graph polylines: the $r = 50\,\text{m}$ and $100\,\text{m}$ curves pass through 2, 8, 18 and 1, 4, 9 at the drawn pixels, matching the axis scale.
- Δv figure: $\Delta\overline{v} = \overline{v}_2 - \overline{v}_1$ points along the midpoint-to-centre direction, as the text says; the limit argument is correct.
- Sim physics: $a_\text{n} = v^2/r$, $N = mg$, the grip test $mv^2/r \le \mu_0 mg$; while sliding, the heading turns at $\mu_0 g/v$ (radius $v^2/(\mu_0 g)$, the speed stays constant). The simplifications (static coefficient while sliding, no steering or rolling) are stated in `model`, so I class them C.
- simState carries an, Ftarve, Fmax and pito; the adapter params v, r, m and pinta match exp-1 and exp-2. Each experiment isolates its varied parameter (r, m and pinta locked in exp-1; r, pinta and v locked in exp-2).
- Sim and kaarre figures: the force diagram from behind has the centre to the left, the friction pointing towards it, N = G, and the acceleration drawn apart from the forces in orange. It agrees with the top view, where the car moves counterclockwise.
- Nyppylä/notko figure and text: N < G on the crest and N > G in the dip, with the same weight $mg$ in both.
- Virhe figure: its only error is F_kp. Valitse a–d each carry exactly one error (N = G, N < G, extra F_kp), and option a has N > G.
- check-1 option figures: zero, tangent, outward and inward; the tangent arrow suits counterclockwise rotation, and only the inward one is correct.
- Centrifugal force is treated correctly: absent in the ground frame, and named as an apparent force only in the rotating frame. Keskeisvoima is never drawn as a force of its own.
- Every option has one correct answer and every distractor's feedback is right (kertaus, pred-1 to pred-3, virhe, valitse, check-1).
