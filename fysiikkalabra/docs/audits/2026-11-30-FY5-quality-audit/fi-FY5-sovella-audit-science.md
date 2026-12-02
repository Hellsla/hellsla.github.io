VERDICT: FAIL
CONTENT-HASH: e15d7cb149da0d0d

## Blocking
- **[Major, A] fy5-s1 b: the safe load limit is rounded up, against the house rule.** The task asks for the greatest load the crane may lift (an "enintään" value). Recomputed: m = (M_max/g + m_v r_v − m_p r_p)/r_max = 2579 kg. The answer key, the rubric (`units_precision`: "m ≈ 2,6 t") and the solution's Vastaus give 2,6 t, which is too much: 2600 kg at 40 m gives a total moment of 608 kNm > 600 kNm. CLAUDE.md and the guardrails (P7) say an "enintään" limit is rounded down, so with two figures the answer is 2,5 t. The tolerance is 3 % around 2580 kg, so a student who rounds correctly to 2,5 t (−3,1 %) fails the check. Fix: answer 2,5 t or 2580 kg, rubric detail "m ≈ 2,5 t (2580 kg)", tolerance and the Hyväksytään myös line to match, and an added reason in the Vastaus (the safe side).
- **[Minor, A] fy5-s1 c: the same rounding direction.** "kärjen suurin kuorma olisi noin 3,1 t" (rubric criterion 3 and the solution). Recomputed 3058 kg (3054 kg with exactly 1,9 t), which rounds down to 3,0 t for a maximum. Write 3,0 t (or ≈ 3050 kg).

## Polish
- **[Minor, B] fy5-s3 c uncertainty argument.** The words "vain 0,02 s" suggest the hand-timing uncertainty is negligible, but in T² it is 2T·ΔT ≈ 0,019–0,034 s². Six points with that random error would give an intercept uncertainty of about 0,029 s², as large as the intercept 0,028 s². The conclusion holds only because the observed residuals (at most 0,0047 s², regression SE of the intercept ≈ 0,004 s²) show that the actual random scatter is much smaller than 0,2 s. Say so in the solution and in the rubric detail ("the observed scatter, not the 0,2 s estimate, shows …").

## Checked
I recomputed every number in an independent script. **s1:** 21,0 m; 471/883/412 kNm; 608 kNm; 1,92 t; v = 1,466 m/s; θ = 0,598°; shift 0,157 m. The force diagram has only G and S, and the tension points up and towards the axis. **s2:** v, 1/r and v² for all five moons agree. Origin-fit slope 1,271·10¹⁷ (residuals < 0,5 %); M = 1,90·10²⁷ kg; r_sync = 160 200 km; height 88 700 km. The JPL radii and periods are right. **s3:** fit slope 1,982, intercept 0,0278 s²; k = 19,9 N/m; k_stat = 20,0 N/m; origin fit 18,9 N/m; m_eff 14 g; v_max = 0,433 m/s (massless 0,446); T ≈ 0,73 s. **s4:** the signal's maxima sit at 1, 5, … ms (1,7) and 3, 7, … ms (−0,3), so T = 4,0 ms and f = 250 Hz. L = 0,686 m; f′ = 244,8 Hz; Δf = 5,2 Hz; a semitone ≈ 14,9 Hz. 94,0 dB → t_v = 1,0 h; P = 0,127 W; the 85 dB upper action value is right. The scope is FY5 only (no ω). The points add up and the rubric criteria match the task texts.

## Scores
Physics/models 5/5 · Quantitative 4/5 (limit rounding) · Consistency 5/5 · Assessment 4/5 · Scope 5/5
