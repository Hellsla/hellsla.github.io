VERDICT: PASS
CONTENT-HASH: d2a4679eae9426f4

## Blocking
(none)

## Polish
- [Minor] s5 b model answer "liike-energiasta katosi kokeessa 2 noin puolet" and teacher.md Tutki line "tarranauhassa katoaa lähes m_B : (m_A + m_B)": the point of this unit is that energy does not vanish. "muuttui sisäenergiaksi (ja ääneksi)" would match the other texts. This is wording, not an error, because it speaks of kinetic energy.
- [Minor] teacher.md Nopeat: the ice-road extra question gives "Reaktiomatka noin 19 m", but the question states no reaction time. The 19 m comes from t_r ≈ 0,86 s in s3, so name that value in the question.
- [Minor] s3 d calls μ = a/g "kitkakerroin" without saying whether it is the sliding or the maximum static coefficient. The unit text's "lukkojarrutuksen rajalla" implies static. This is fine at FY9 level (C).

## Checked
- Independent script (scratchpad recompute.py) recomputed every number from the task data with my own formulas, side by side with the stated values. All agree within rounding. That covers the hook (51 200 kg·m/s, 41 → 20 kJ); the aineisto (41,7 %, jousi 1,7 %, kumi 25 %, momentum within 2 %; mistakes 58,34 / 1,39 / 65,0); kimpoaminen −1,8; märkä tie 53/84 m; pyöräily 13,48 and mistakes; pienvesivoimala 3,302 MW and mistakes; turvavyö 6,48 kN (9,4 × weight); taklaus 1,182 m/s, 2446 → 119 J; tarkistus-2 53,6 % and 7,11; ice extra ≈ 270 m. It also covers the Sovella tasks: s1 26,58 / −19,73 kJ / 48,13 N / 769 N; s2 0,01015 / 0,57 / 85 % / 1,632 m; s3 a least-squares fit (t_r 0,864 s, a 6,26 m/s²; the line passes through (10; 1,66) and (25; 2,86)), μ 0,637, 85,6 m; s4 3,375, 9,5 and 12,7 MW; s5 −11,9 / −6,3 / −3,7 / −2,9 %, 54 % KE lost, 0,011 m/s² deceleration; s6 3,431 / 2,611 / 4926 J / 916 kN / 7,14 K; s7 2,04 m, −15 J, 2,5 N, 5,0 and 6,3 m/s, μ 0,14, 20°, d 5,0 m/s; s8 5,4 N s, 12,56 m/s, 33,9 J, 8,04 m, −6,49 J, 1,0 N, 19 %.
- Figures: the catalog descriptions of fy4-8/palkit-asteikko (40 J, 25 J), fy4-9/tarkistus-kolmio (900 N, 12 ms; grid 100 N × 2 ms, so 27 squares) and fy4-9/pysaytys (80 N/0,039 s, 20 N/0,157 s, equal areas) match the tasks. The törmäys figure is to scale (arrows 160:80 px, E_k bars 160:80, p bars equal). Unit.md's derivations are symbolic first and correct (stopping distance, ρQgh, ½ρAv³ with the condition of constant efficiency below rated power).
- Every choice item has exactly one correct option, and each distractor's feedback is right. The conditions of momentum conservation are stated each time.
- Rubrics: part points add up (15·6 + 20 + 14 = 124, as teacher.md says). Every criterion asks only for what its task gives. "Hyväksytään myös" covers kinematic, regression and grid-count routes.
- Guardrails: no "lämmöksi" except in the student report's misconception (s5); ΔU = cmΔT with no change of state stated; efficiency ≤ 100 %; the fit and extrapolation wording follows the guardrails.
- Scope: FY4 (and FY1-4, FY3-6 for s3 and s6). No later-course physics.
- practice.py hash units/fy9-sailymislait fb2853d99923d90c and unit hash d2a4679eae9426f4 were the same at start and end.
