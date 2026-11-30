VERDICT: PASS
CONTENT-HASH: abff12701a0ab5c6

## Blocking

## Polish
- lesson.md:121 (and inquiry.json hook) — "nopeus … oli ylityksen aikaan $15{,}341\,\text{km/s}$": per the scope note this is JPL's mission-status speed, and Periaate says the probe slowed about 0,1 km/s since 2018 (effect under 0,1 AU). — Drop "ylityksen aikaan" or date the JPL value.
- lesson.md:52/57 — the slope formula is named *keskivauhti* (the teacher's MAFY name), while the text before it allows $v<0$ for the walker. — Optionally add "(vauhti on $|v|$, kun $v<0$)" after it.
- inquiry.json aineisto, correct-option feedback — the slope is read from two raw points (1,0 s and 5,0 s), not from the fitted line the task asks for. (guardrail "Fits"); the fit gives 0,49 m/s and 0,44 m, so the conclusion stands. — "Sovitetulta suoralta luetaan …".

## Checked
- One script recomputed the worked example: 2922 d; $v = 1\,325\,462$ km/d $= 0{,}0088602$ AU/d; 25,89 AU; 144,89 AU $= 2{,}17\cdot10^{10}$ km. The reasonableness check gives 3,16 AU/a. The 15 Feb 2026 model value is 142,56 AU.
- Gravity slowdown from 119 to 145 AU: $\Delta v = GM(1/r_1-1/r_2)/v \approx 0{,}087$ km/s, so "noin 0,1 km/s, mitätön" is right. The Earth/Sun distance offset of up to about 1 AU, and "alle prosentti", are right.
- The round-1 blocking item is fixed: the aineisto distractor's feedback now says *yleensä*.
- Pysähdys (18 m; −2,0 m/s and |v| = 2,0 m/s; 25 m/s), the 72 km/h conversion and the misconception (10/14 m; 4,0→8,0 m) are right.
- Ennuste 1 and 2, koe-1 and koe-2: the setups lock s0 and v and vary t (slider step 0,5 s, so 2, 4 and 8 s can be reached). simState gives `s` and `ds`. The ratios (2,0; 5,0 and 3,5 m/s) and the conclusion's model answer are right.
- Aineisto: the fit gives 0,491 m/s and 0,438 m; the ratios are 0,90/0,75/0,633/0,625/0,56. Exactly one option is correct.
- Virhe (23 m vs 33 m), siirto (390 m; mistakes 1092 and 270 m; two significant figures justified), tarkistus-2 (4,0 m; mistakes 7 and 3) and check-c2 are right. The exit ticket (30 km; 10 m) is right too.
- Graph figure, checked in pixels: 3 m/s, $s_0 = 5$ m, triangle Δt = 2 s and Δs = 6 m. It is to scale.
- sim.js implements $s = s_0 + vt$. Its limits are in the model box. The slope readout $(s(6)-s(2))/4\,\text{s} = v$ is right, and the 60 m range covers $s_0+vT$.
- Scope FY1 (linear models, no forces); the hash was the same at the start and at the end.
