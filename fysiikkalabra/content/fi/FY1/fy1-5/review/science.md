VERDICT: PASS
CONTENT-HASH: 307e67f5fe66db79

## Blocking

## Polish
- lesson.md:52 — "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan, joten nopeus on positiivinen" is not true of the whole chapter: the stop-and-think at lesson.md:42 has a walker with v = −2,0 m/s — limit the sentence, e.g. "Simulaatiossa ja laskuesimerkissä …".
- inquiry.json:258 — the task says to read the speed from the fitted line, but the feedback computes it from the raw points at 1,0 s and 5,0 s (guardrails: slope from two points on the fitted line). The result ≈ 0,5 m/s is unaffected — read the line instead: about 0,9 m and 2,9 m, Δs ≈ 2,0 m.
- lesson.md:121 and inquiry.json:18 — 15,341 km/s is said to be the speed at the crossing. The packet's source is JPL's mission status page and gives no date for the value, and I could not check it (JPL Horizons is blocked here). The slowdown over the 8 years is only 0,09 km/s, so the result changes by at most about 0,15 AU — confirm the date or write "noin".
- lesson.md:121 — s₀ = 119,0 AU (Burlaga et al. 2019) differs from the course scope note's 119,7 AU — align the scope note or explain the difference.

## Checked
- One script with my own formulas recomputed the numbers of the worked example, stop tasks, predictions, aineisto, Etsi virhe, siirto, tarkistus-2 and exit ticket: all agree.
- Voyager: 2922 d, 0,0088602 AU/vrk, 144,89 AU, 2,17·10¹⁰ km; 142,56 AU on 15.2.2026.
- Solar gravity integrated over 2922 d: slowdown 0,087 km/s, lag 0,078 AU; the text's "noin 0,1" and "vajaat 0,1 AU" hold.
- Aineisto: least squares 0,49 m/s and 0,44 m; s : t falls from 0,90 to 0,56.
- Simulation run in the browser: s and Δs match s₀ + vt and vt in 16 combinations, up to the 60 m track end; normal playback runs in real time.
- Experiments 1 and 2 lock s₀ and v, vary only t and measure the right keys.
- Every choice item has exactly one correct option; distractor feedback, hints and mistake values (1092, 270; 7, 3) are right.
- Figures: graph to scale (3 m/s, 5 m offset, 2 s / 6 m triangle); motion spacing equal; the four option figures match their texts.
- Model limits (constant speed, model value against measurement, Earth–Sun distance difference) are stated where used.
- Scope: stays within s = s₀ + vt.
