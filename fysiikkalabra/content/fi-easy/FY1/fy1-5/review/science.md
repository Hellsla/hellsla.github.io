VERDICT: PASS
CONTENT-HASH: df3af4027b8987fc

## Blocking

## Polish
- lesson.md:121 (and inquiry.json hook) — "Luotaimen nopeus … oli silloin $v = 15{,}341\,\text{km/s}$": the scope note gives this as JPL's mission-status speed, and Periaate says the probe slowed about 0,1 km/s from 2018 to 2026. The effect is under 0,1 AU. — Drop "silloin" or date the JPL value. (Same as fi.)
- lesson.md:55 — "Tasaisessa liikkeessä nopeus on sama kuin keskivauhti" holds only for $v>0$. It does follow the sentence that limits this chapter's examples to the positive direction, so this is not an error. — Optionally add "kun kappale liikkuu positiiviseen suuntaan".
- inquiry.json aineisto, correct-option feedback — the slope is read from two raw points, not from the fitted line (guardrail "Fits"). The fit gives 0,49 m/s and 0,44 m, so the answer stands. — "Sovitetulta suoralta luetaan …".

## Checked
- The round-1 blocking item is fixed: the aineisto distractor's feedback now says *yleensä*. Since my last report, git shows only this change and the ratio 0,62→0,63 (2,5 : 4,0 = 0,625, either rounding is fine).
- One script compared fi-easy with fi. inquiry.json has the same structure: ids, correct options, choice counts, numeric answers, tolerances, mistakes, and experiment initial/locked/vary/min/measure keys. Every number in inquiry.json and exit-ticket.json matches fi. In lesson.md only "8 vuodessa" became "Kahdeksassa vuodessa".
- Worked example: 2922 vrk, 0,0088602 AU/vrk, 144,89 ≈ 144,9 AU, 2,17·10¹⁰ km. The model gives 142,56 AU for 15 Feb 2026, against 143,05 AU from Earth. The ±1 AU offset and the slowdown of about 0,087 km/s are right.
- Pysähdys (18 m; −2,0 m/s and |v| = 2,0 m/s; 25 m/s), the misconception, virhe (23 m), siirto (390 m), tarkistus-2 (4,0 m) and the exit ticket (30 km; 10 m) are right.
- The simpler sentences keep every causal step: why the position is not proportional to time, and why the values are model values.
- sim.js is the same as fi (s = s0 + vt; simState gives s and ds).
- The hash was the same at the start and at the end.
