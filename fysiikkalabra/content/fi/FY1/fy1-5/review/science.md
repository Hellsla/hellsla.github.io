VERDICT: FAIL
CONTENT-HASH: 33f57371ab3a9646

## Blocking
- inquiry.json:253 (aineisto, distractor "Pisteet eivät ole täsmälleen suoralla…", feedback) — B: "Mittauspisteet poikkeavat aina hieman suorasta" states as universal what holds only usually; a point can lie on the fitted line (guardrails "Fits": *yleensä*). — "Mittauspisteet poikkeavat yleensä hieman suorasta mittausepävarmuuden vuoksi."

## Polish
- lesson.md:121 — "nopeus … oli ylityksen aikaan $15{,}341\,\text{km/s}$": the scope note gives this as the JPL mission-status speed, and Periaate says the speed fell by about 0,1 km/s over 2018–2026, so "ylityksen aikaan" is probably the wrong date. The effect is under 0,2 AU. — Drop "ylityksen aikaan" or cite the mission-status page.
- lesson.md:52/57 — "Tämän luvun esimerkeissä … positiiviseen suuntaan" comes right after the walker with $v = -2{,}0$ m/s, and the slope formula is named *keskivauhti* while the text calls the slope a signed velocity. — Qualify it (speed is $|v|$ when $v<0$).
- inquiry.json:249 — the slope is read from two raw points, not from the fitted line the task asks for. The fit gives 0,49 m/s and 0,44 m, so the answer is unchanged. — "Sovitetulta suoralta…".

## Checked
- One script recomputed the worked example: 2922 d; 0,0088602 AU/d; 144,89 AU = 2,17·10¹⁰ km. The 15 Feb 2026 model value is 142,56 AU, and the reasonableness check gives 3,16 AU/a.
- Gravity slowdown at about 130 AU: 0,089 km/s over 8 a, a distance effect of 0,07 AU, so "mitätön" is right. In February Earth is on the far side from the probe (about +0,6 AU), which fits 142,6 vs 143,05 AU.
- Pysähdy, the misconception, ennuste-1/2, koe-1/2 ratios, virhe (23/33 m), siirto (390 m; mistakes 1092/270), tarkistus-2 (4,0 m; mistakes 7/3) and the exit ticket (30 km, 10 m) are all right.
- Aineisto: the least-squares fit gives 0,491 m/s and 0,438 m; the ratios are 0,90/0,75/0,63/0,62/0,56.
- Graph figure in pixels: v = 3 m/s, $s_0$ = 5 m, Δt = 2 s, Δs = 6 m; to scale.
- sim.js is s = s0 + vt. simState gives s and ds; the experiments lock s0 and v and vary t (up to 10 s). The triangle readout equals v.
- Each choice has exactly one correct option, and every distractor's feedback is right.
- The hash was the same at the start and at the end.
