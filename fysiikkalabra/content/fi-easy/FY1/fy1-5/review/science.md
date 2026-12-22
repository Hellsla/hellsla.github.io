VERDICT: PASS
CONTENT-HASH: fb8ec02bffd93f91

## Blocking

## Polish
- lesson.md:52 — "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan. Siksi nopeus on positiivinen" is not true of the whole chapter: the stop-and-think at lesson.md:42 has a walker with v = −2,0 m/s — limit the sentence to the simulation and the worked example.
- lesson.md:30 — "paikka s on sama kuin kuljettu matka" also needs motion in the positive direction (stated at line 52) — add "ja kappale liikkuu positiiviseen suuntaan".
- inquiry.json:258 — the task says to read the speed from the fitted line, but the feedback uses the raw points at 1,0 s and 5,0 s (guardrails: slope from two points on the line). The result is unaffected — read the line: about 0,9 m and 2,9 m.
- inquiry.json:266 — s : t "pienenee tasaisesti" is inexact: the drops are unequal (0,15, 0,12, 0,01, 0,07 m/s) — write "pienenee".
- lesson.md:121 — 15,341 km/s is said to be the speed at the crossing; the packet's source gives no date for it, and I did not verify it. The slowing over 8 years is only 0,09 km/s, so the answer changes by at most about 0,15 AU — confirm the date or write "noin".

## Checked
- One script recomputed the lesson's and inquiry's calculated results; all agree: 2922 d, 0,0088602 AU/vrk, 144,89 AU, 2,17·10¹⁰ km, 142,6 AU (15.2.2026), 390 m (mistakes 1092, 270), 4,0 m, 23 m, exit ticket 30 km and 10 m, aineisto fit 0,49 m/s and 0,44 m.
- Solar gravity integrated numerically over 8 years: speed −0,087 km/s, distance −0,078 AU; the text's "noin 0,1 km/s" and "vajaat 0,1 AU" are right.
- Simulation code changed only in the decimal sign. Run at eight settings, koe-1 and koe-2 values included: s, Δs and the slope readout match s₀ + vt, with a decimal comma.
- koe-1 and koe-2 lock s₀ and v and vary only t.
- Graph figure to scale (v = 3 m/s, s₀ = 5 m, Δt = 2 s, Δs = 6 m); the four option figures match their texts.
- Every choice has exactly one correct option; distractor feedback is right apart from the wording above.
- Sign of v, speed |v| and Δs against distance agree in the formula section, summary and checks.
- Voyager comparison keeps distance from Earth and from the Sun apart and claims only about 1 AU accuracy.
