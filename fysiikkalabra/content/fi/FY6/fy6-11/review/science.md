VERDICT: PASS
CONTENT-HASH: ad066a96fdf3fbed

## Blocking

## Polish
- inquiry.json tarkistus-2 (correct and "yhtä suuri kaikissa" feedback) — the feedback says the field lines at $C$ "ovat harvassa", but the abc figure draws no line near $C$ at all. A student could read that as zero field. The model gives about 35 µN at $x = 12\,\text{cm}$, so the field is weak but not zero. — Either draw one or two fringing lines reaching past the plate end, or reword the feedback to "viivoja on vähän tai ei lainkaan; kenttä on heikompi".
- assets/sims/fy6/fy6-11/sim.js lines() — the field lines start evenly spaced on the inner face of the + plate, so almost none leave the gap. The sim shows no lines outside the plates while the sensor reads 35–53 µN at $x = 11$–$12\,\text{cm}$. That is a C-level limit of the picture. One sentence in `howto` would cover it: "kenttäviivoja piirretään vain levyjen välistä; levyjen ulkopuolista kenttää näyttävät kenttävektorit".
- lesson.md "Yhtälö pätee vain…" paragraph — "ukkospilven alla kenttä voi olla jopa kymmeniä kilovoltteja metriä kohti" is at the upper edge for ground level: typical values are about 5–15 kV/m, and corona space charge limits them. "noin kymmenen kilovolttia metriä kohti tai enemmän" is safer.
- inquiry.json tarkistus-1 prompt — "Elektroni on levossa" can be read as a steady state, but an electron cannot hover there because its weight is negligible. "on hetkellisesti levossa" or "tuodaan levossa" removes the doubt.

## Checked
- Independent recomputation in one script: text $5{,}0\cdot10^4$ N/C, $2{,}0\cdot10^4$ and $5{,}0\cdot10^5$ V/m; electron force $8{,}0\cdot10^{-15}$ N and weight $8{,}9\cdot10^{-30}$ N; oil drop $q = 4{,}807\cdot10^{-19}$ C, $n = 3{,}0$; koe-2 $5\cdot10^4$ N/C (mistakes 50 and $2\cdot10^{-5}$); koe-3 2000 V (mistake $2\cdot10^5$); virhe answers 400, 36 and 0,40 against the correct $4{,}0\cdot10^4$; siirto 1333 m/s² (mistakes 1,333 and 2,667; weight 0,74 %; $a/g \approx 136$); exit ticket $3{,}0\cdot10^5$ V/m; kertaus 24 nN. All agree.
- Checked the sim's strip model by hand: the $\int\ln r$ antiderivative, the strip field components, the antisymmetric ±U/2 solve (zero net charge, so the gauge does not matter). `lesson-answers.py` is a faithful copy.
- Ran an independent 200-line-charge model. It reproduces the sim within 0,4–3 %: uniform for all $h$ and all $d$ from 2 to 6 cm, $Ed = U$, flat to about 7 cm, 76–78 µN at the plate end, about 9 kV/m at 14 cm. The profile figure's numbers (38 and 9 kV/m) are right.
- Experiments: each one locks every parameter except the varied one; the initial values are inside the slider ranges ($h = 1$ is valid for $d = 2$); `simState.F` $= |q|E$.
- Predictions: exactly one correct option in each; every distractor's feedback gives the right reason and the model's numbers.
- Derivation of $E = U:d$ from $W = qEd = qU$; the unit identity V/m = N/C; the condition (wide plates, far from the ends) is stated where the formula is used.
- Directions: $\overline{F} = q\overline{E}$, the negative test charge, and the electron figure ($F$ and $a$ up, $v$ blue, curving towards +).
- Plate-field mechanism (lateral components cancel, the near/far trade-off on a wide plate) and the outside fields cancelling: correct at this level.
- Worked example: solved symbolically first, the sign from the force balance, 2 significant figures justified, the check is real.
- Model box: 2D, conductor plates, the ball does not disturb the plates, weight not shown, values called model values.
