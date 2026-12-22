VERDICT: PASS
CONTENT-HASH: d5c5a49b83609eaf

## Blocking

## Polish
- lesson.md:223 (and inquiry.json hook, tarkistus-3 model) — the speed $15{,}341\,\text{km/s}$ is JPL's present-day status value, yet the text calls it the speed "ylityksen aikaan". Integrated solar gravity from 119 to 145 AU gives Δv ≈ 0,09 km/s, so the 2018 speed was about 15,43 km/s. The effect on the result is under 0,1 AU (C level), but the attribution is not exact — say "nykyään noin" or "lähes vakio".
- lesson.md:223 — $s_0 = 119{,}0\,\text{AU}$ (Burlaga et al. 2019, correctly sourced) differs from the course scope note's 119,7 AU, which fy1-2 uses. The guardrail says numbers agree between chapters or the difference is explained. A short note would cover it, or take one value for the whole course (the 0,7 AU difference stays inside the ±1 AU comparison).
- lesson.md:159 — the `kaavat` name "keskivauhti" sits beside a text that defines a signed velocity (negative slope at line 141). It is consistent only because line 154 limits the examples to the positive direction. A reader may still mix up vauhti and nopeus here.
- lesson.md:271 — the reasonableness check rounds 3,17 AU/a up to 3,2 and then gets 8 · 3,2 ≈ 26 AU. With 15 km/s the honest figure is ≈ 25 AU, and "≈ 145 AU" still follows. The check is real but a little circular.

## Checked
- One script recomputes every lesson and inquiry number. All match: 2922 days, 1 325 462 km/vrk, 0,0088602 AU/vrk, 144,89 AU ≈ 2,17·10¹⁰ km, 142,6 AU on 2026-02-15, Δv(grav) ≈ 0,09 km/s ("noin 0,1"), every pysähdy, 72 and 90 km/h, ennuste-2 14 m, virhe 23 m, siirto 390 m (mistakes 1092 and 270), tarkistus-2 s₀ = 4,0 m (mistakes 7 and 3), exit ticket 30 km and 10 m.
- Aineisto data: least-squares v = 0,49 m/s and s₀ = 0,44 m. The by-eye value 0,475 rounds to ≈ 0,5. The ratios s:t are 0,90/0,75/0,63/0,63/0,56 and fall steadily, so the correct option is the only right one.
- The graph figure is to scale: slope 3 m/s, offset 5 m, triangle Δt = 2 s, Δs = 6 m. The motion figure has equal spacing.
- The simulation implements s = s₀ + vt and Δs = vt. The slope triangle (pos(6)−pos(2))/4 = v. The ranges keep s ≤ 60 m = the track. Wheel rotation, the arrow length ∝ v and playback speed affect only drawing and pace. simState gives s and ds.
- koe-1 and koe-2 lock s₀ and v and vary t. The initial values lie on the slider steps, and the koe-2 capture shows s₀ = 6 m and v = 2 m/s locked. The suggested times stay inside the track.
- Every prediction, check and Etsi virhe item has exactly one correct option. The distractor feedback is correct, including check-c2 (horizontal (t, s) line means at rest).
- Sign convention: negative slope means motion in the negative direction and speed = |v|. This agrees with the glossary.
- The model limits are stated: constant speed, gravity's small effect, model value versus JPL's Earth distance (±1 AU from Earth's orbit).
- Scope: stays inside FY1 (s = s₀ + vt as a linear model). No forces or vectors beyond the sign.
