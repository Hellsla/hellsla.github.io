VERDICT: PASS
CONTENT-HASH: 71338a3df1f75cbd

## Blocking

## Polish
- lesson.md:43 and inquiry.json:357 — "Kiihtyvyys tarkoittaa nopeuden muutosta" is looser than the chapter's own *Pohjatiedot* ("kertoo, kuinka nopeasti kappaleen nopeus muuttuu") — e.g. "Kiihtyvyys kertoo, kuinka nopeasti nopeus muuttuu, ei pelkästään vauhdin muuttumista."
- lesson.md:1 — the title says *jaksonaika*, the text only *kierrosaika* — say once at line 62 that kierrosaika is the period (jaksonaika) of circular motion.
- sim.js:162 — the current velocity arrow has a minimum length (14 px), so at r = 0,5 m, T = 4 s it is drawn longer than to scale (about 9 px), while koe 2 asks the student to compare arrow lengths. The values the experiment names (1, 2, 3 m) are to scale — lower the minimum or mention it in *Mallin oletukset*.
- sim.js:204 — `\Delta\overline{v} = 0` — a zero vector is `\overline{0}`.

## Checked
- Read: the whole packet (lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, sim-spec.md, sim.js, guardrails) and CLAUDE.md; figures 2–9 (390 px) and the simulation at 1280 px opened.
- Recomputed: worked example 28,90 m/s and 104 km/h; retrieval 9,42 / 4,71 m; Etsi virhe 13,2 and 6,60 m/s; Earth 29,89 km/s; grinder 71,99 m/s; every listed mistake value; exit ticket 0,25 1/s, 4,0 s, 3,0.
- Definitions of uniform circular motion, velocity (vector) and speed, T, f and v agree in theory, summary, options and feedback.
- Net force and acceleration are inward; the straight path after release is explained by Newton's first law, with friction and vertical forces stated.
- Simulation run in the browser: r = 1 m, T = 4 s gives v = 1,57 m/s, and r = 3 m, T = 2 s gives 9,42 m/s; after release α = 90° and v_irti = v.
- Experiments 1–3 lock the other parameter and measure the keys simState holds.
- Figures: tangents, the option paths, the Δv triangle and the 1 : 2 arcs and velocity arrows are right.
- Every choice has exactly one correct option; the feedback is right.
- Scope: no angular quantities, no a_n formula.
