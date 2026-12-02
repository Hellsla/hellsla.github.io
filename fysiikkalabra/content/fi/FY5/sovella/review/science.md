VERDICT: PASS
CONTENT-HASH: be5c1757398a1984

## Blocking
None.

## Polish
- fy5-s1 b `answer.value` 2580 kg is slightly above the limit (it gives 600,4 kNm). The text answers 2,5 t (at most 2579 kg). Use 2579 so the metadata matches the safe-side answer. The tolerance is not shown to students, because FY5 is not in LONG_CHECK_UNITS.
- fy5-s1 c: the tip load with +1,9 t is 3054–3058 kg. "≈ 3,0 t" is rounded down, which is right for a limit. Saying "pyöristetty alas" as in b would make the two parts consistent.
- fy5-s3 c: a 0,02 s uncertainty in T is about 0,026 s² in T² near 0,65 s, which is close to the intercept 0,028 s². The conclusion still holds because it rests on the observed scatter (at most 0,0047 s²). Saying so would stop a careful student from objecting.

## Checked
- I recomputed every number in my own script. s1: r = 21,0 m; m_max = 2579,05 kg, and 2,6 t gives 608,2 kNm, so the rounding-down fix is correct and consistent across the rubric, the Vastaus and Hyväksytään myös. Also 412 / 608 kNm, Δm_v = 1916 kg, v = 1,466 m/s, a_n = 0,102 m/s², θ = 0,598°, offset 0,157 m. s2: v, 1/r and v² for all five moons (γM per moon 1,266–1,272·10¹⁷); fit through the origin 1,271·10¹⁷ → M = 1,90·10²⁷ kg; synchronous r = 1,602·10⁸ m, altitude 88 700 km; 318 Earth masses, 9,5·10⁻⁴ of the Sun's mass. s3: T² values, LSQ slope 1,982 and intercept 0,0278, the drawn line passes (0,100; 0,226) and (0,350; 0,722); k = 19,9; static k = 20,02 (0,6 %); m_add = 14 g; origin-forced k = 18,89; v_max = 0,433 m/s (massless 0,446), T = 0,725 s; static stretch 12 cm > A. s4: the signal function's high and low peaks at 1/5/… and 3/7/… ms, T = 4,0 ms; L = 0,686 m; f′ = 244,75 Hz, Δf = 5,25 Hz, semitone 14,9 Hz; 94,0 dB, n = 3,01, t = 1,0 h; P = 0,127 W.
- Models and conditions: moments about the horizontal axis A with the vertical-axis misconception addressed; FBD (only G and S, a_n separate, S = G/cos θ in the 20° drawing, which is labelled as exaggerated); the m ≪ M and point-mass assumptions; the effective spring mass m/3 stated as the task's model; open–open pipe λ = 2L; point source in a free field stated; 3 dB exchange rate; action values 80/85 dB.
- Scope: within FY5 (no ω, no rotational dynamics). Units and significant figures are justified. Each part's criteria add up to its points. Every criterion asks only what its task gives.
- Hash be5c1757398a1984 is the same at the start and the end.
