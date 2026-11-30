VERDICT: FAIL
CONTENT-HASH: 2bdea224098ab90f

## Blocking
- inquiry.json:253 (aineisto, distractor "Pisteet eivät ole täsmälleen suoralla…", feedback) — B: "Mittauspisteet poikkeavat aina hieman suorasta" states as universal what holds only usually; a measured point can lie on the fitted line (guardrails "Fits": *yleensä*). — "Mittauspisteet poikkeavat yleensä hieman suorasta mittausepävarmuuden vuoksi." (Same fix as fi and en.)

## Polish
- lesson.md:121 — "Luotaimen nopeus Aurinkoon nähden oli silloin $v = 15{,}341\,\text{km/s}$": the scope note gives this as the JPL mission-status speed, and the Periaate step says the speed fell by about $0{,}1\,\text{km/s}$ over 2018–2026. "Silloin" is probably the wrong date for this value. — Drop "silloin" or cite the mission-status page.
- lesson.md:55 — "Tasaisessa liikkeessä nopeus on sama kuin keskivauhti" holds only for $v > 0$; for $v < 0$ the average speed is $|v|$ (the lesson's own walker example). — "…kun kappale liikkuu positiiviseen suuntaan".
- lesson.md:52 — "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan" comes just after the walker example with $v = -2{,}0\,\text{m/s}$. — Qualify it.
- inquiry.json:249 — the slope is read from two raw points, not the fitted line. The fit gives 0,49 m/s and 0,44 m, so the answer is unchanged.

## Checked
- A script compared every number in lesson.md, inquiry.json, exit-ticket.json and the SVGs with the Finnish version, which I recomputed independently. Only "8 vuodessa" is written "Kahdeksassa vuodessa"; no value changed.
- inquiry.json matches fi: the same correct options, numeric answers, tolerances, mistakes, experiment initial, locked, vary, min and measure keys.
- sim.js is identical to the one reviewed for fi (s = s0 + vt; simState gives s and ds).
- The clarifying phrases ("kumoavat eli osoittavat vääräksi", "täsmäävät eli sopivat yhteen", "vrk eli vuorokausi") are correct.
- Worked example: 2922 vrk → 144,89 AU ≈ 144,9 AU. The model gives 142,6 AU on 15 Feb 2026 against 143,05 AU from Earth, which fits the explanation.
- The Selitystehtävä model answer matches the Esimerkki and the theory.
- The hash was the same at the start and at the end.
