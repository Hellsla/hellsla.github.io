VERDICT: PASS
CONTENT-HASH: 2c8e64e6c3a1c418

## Blocking
(none)

## Polish
- [Minor] Finnish-source (same symbols in the Finnish chart). `unit.md` fig `kartta`: "$E = F_E/Q$" (field) and "$E = \tfrac12 CU^2$" (energy) give E two meanings in one chart. The formula section and the kipina figure write "$W = \tfrac12 CU^2$". "$\Sigma\Delta V = 0$" is correct, since V is the unit's potential, but the derivation it points to writes "$U - RI - U_\text{D} = 0$". This is not a physics error, so Minor for science. Fix in both languages: $W = \tfrac12 CU^2$, and $U - RI - U_\text{D} = 0$.
- [Minor, B] Finnish-source. s6 c: "How much does the speed of the satellite change". The satellite "is raised to a higher orbit", and a higher circular orbit is slower. The 349 m/s is the Δv of the thrust alone. The solution and the rubric say this, so no grading is wrong. Fix: "How large a velocity change Δv does the thrust alone give the satellite?"
- [Minor, B] Finnish-source. Common mistakes: "the other half turns into internal energy of the conductors during charging". This holds only for charging from a constant-voltage source, which gives $QU$. Fix: state that condition.
- [Minor] Finnish-source. The s1 tasks and solution use $F_\text{s}$ (*sähkö*), but the formulas use $F_E$. The Key idea writes $q\overline{E}$, but the formulas use $Q$. Fix: $F_E$ and $Q$ throughout.

## Checked
- One script reproduced all 30 Sovella and 6 inquiry answers, each within 0.3 % and with the right sign. It also checked:
  - s1: the exact distance 6.354 cm.
  - s3: least-squares fit 353.7 pF·mm and 22.2 pF; through the origin gives 390, too large; the teacher's 0.71 mm is right.
  - s4: 1.5 mV, 11.5 kV and 4 mm.
  - s5: the seven powers.
  - s6: 1.76 kW = Pk and F = 2P/v.
  - Spark: 0.9 µC and 4 mJ.
  - Every distractor value.
- One correct option, with correct feedback, in every multiple-choice question. s1 FBD forces and directions are right. Points: 7 × 15 + 20 = 125.
- English against Finnish: the JSON is identical in structure, flags, answers, tolerances, points and numbers, and the markdown and SVG numbers match. The translation adds no physics error.
- Hash unchanged at start and end.

## Scores
1 physics and mathematical correctness 4 · 6 physics of data and uncertainty 5
