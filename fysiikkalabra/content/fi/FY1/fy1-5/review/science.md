VERDICT: FAIL
CONTENT-HASH: 33f57371ab3a9646

## Blocking
- inquiry.json:253 (aineisto, distractor "Pisteet eivät ole täsmälleen suoralla…", feedback) — B: "Mittauspisteet poikkeavat aina hieman suorasta" states as universal what holds only usually; a measured point can lie on the fitted line (guardrails "Fits": *yleensä*, never an absolute). — Write "Mittauspisteet poikkeavat yleensä hieman suorasta mittausepävarmuuden vuoksi."

## Polish
- lesson.md:121 — "Luotaimen nopeus … oli ylityksen aikaan $v = 15{,}341\,\text{km/s}$ (NASA/JPL)": the scope note gives 15,341 km/s as the JPL mission-status speed, and the Periaate step itself says the speed fell by about $0{,}1\,\text{km/s}$ over 2018–2026, so "ylityksen aikaan" is probably the wrong date for this value. The effect on 144,9 AU is under 0,2 AU. — Drop "ylityksen aikaan" or cite it as the mission-status value.
- lesson.md:52 / 57 — "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan" sits just after the walker Pysähdy with $v = -2{,}0\,\text{m/s}$, and the slope formula is named *keskivauhti* although the text calls the slope a velocity that can be negative. — Say "Kaavaesimerkeissä…", or add that for $v < 0$ the speed is $|v|$.
- inquiry.json:249 — the slope is read from two raw points (1,0 s and 5,0 s), not from the fitted line the task asks for (guardrails "Fits"). The least-squares slope is 0,49 m/s and the intercept 0,44 m, so the answer is unchanged. — "Sovitetulta suoralta luettuna…".
- inquiry.json (aineisto, third choice feedback) — "pienenee tasaisesti" (0,63 → 0,62 is barely a drop). — "pienenee".

## Checked
- One script recomputed every number: 2922 d; 1 325 462 km/d; 0,0088602 AU/d; 144,89 AU = 2,17·10¹⁰ km; 15 Feb 2026 142,56 AU; reasonableness 3,16 AU/a.
- The gravity slowdown at about 130 AU is 0,089 km/s over 8 a, a distance effect of 0,07 AU: "noin 0,1 km/s, mitätön" is right.
- The Earth-vs-Sun explanation: in February Earth is on the far side from Voyager 2, so the Earth distance is about 0,6 AU larger than the Sun distance. The 0,5 AU difference fits.
- Pysähdy items (18 m; −2,0 m/s; 25 m/s; 20 m/s), the misconception (10 m, 14 m), ennuste-1/2, koe-1/2 ratios, virhe (23 m, 33 m) and siirto (390 m; mistakes 1092 and 270) are all right.
- tarkistus-2 gives 3,0 m/s and $s_0 = 4{,}0$ m (mistakes 7 and 3). The exit ticket gives 30 km and 10 m.
- The aineisto least-squares fit gives 0,491 m/s and 0,438 m; the ratios s:t are 0,90/0,75/0,63/0,62/0,56.
- Graph figure measured in pixels: v = 3 m/s, $s_0$ = 5 m, triangle Δt = 2 s, Δs = 6 m; to scale.
- sim.js implements s = s0 + vt. simState gives s and ds; the experiments lock s0 and v and vary t (max 10 s ≥ 8 s). The triangle readout (pos(6) − pos(2))/4 equals v, and the 0–60 m range fits the slider limits.
- Every option has exactly one correct answer, and each distractor's feedback says correctly why it is wrong.
- The hash was the same at the start and at the end.
