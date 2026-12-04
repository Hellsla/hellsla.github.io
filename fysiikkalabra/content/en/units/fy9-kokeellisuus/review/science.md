VERDICT: FAIL
CONTENT-HASH: e4bee8a4ce17798a

Round 3 full review: unit.md (both new skill paths), inquiry.json, teacher.md, unit.json and the Sovella set s1–s10 (tasks, solutions, answers.py, figures.py).

## Blocking
- **A (7, assessment): s9 a rubric does not grade the voltmeter.** The task asks for the places of "both meters". The solution and model figure put the voltmeter in parallel with the variable resistor and the ammeter between the battery and the voltmeter's junction, and part c depends on that. The 3 points are "battery, variable resistor and ammeter in series" (2) and "symbols right" (1). So a diagram with the voltmeter in series, which Yleisiä virheitä names as a mistake, still gets 3/3. Fix: the 2-point criterion (or a split 1 + 1) should require the voltmeter in parallel with the variable resistor and the ammeter on the battery side of its junction. fi has the same gap.

## Polish
- s9 d model: "reduces the voltmeter reading by the same amount every time". $R_\text{A}I$ grows with $I$. Say "by $R_\text{A}I$ at each current, the same in every repetition".
- inquiry `virhe-ja-muutos`, ammeter distractor feedback: "would add a constant to the measured resistance" holds only when the voltmeter spans the ammeter too. Add that condition.
- s10 c prompt: "what percentage this is of $\sin\alpha_1$". "This" means the change of the sine, not $0.5^\circ$, so word it that way.

## Checked
- Recomputed everything in one script, in parallel with answers.py:
  - Worked example: $c$ = 4762/4663/4839, mean 4755 → 4750, $\Delta c$ = 88 → 90, 13 %, 15.8 kJ/2.2 kJ/12 %. Minute rises add up to 18.91 K, and the first one is below the lossless 4.30 K. Improved $\Delta T$ = 21.4 K (lossless 21.48 K), 4206.
  - Crate: G 196, components 40.0 and 69.3, N 156.2. The figure is to scale at 0.5 px/N (98/78/40/34.5 px, $T$ at 30°). The student's figure has N = G, a nonexistent $F_\text{motion}$ and a correct $T$, and the text says the same.
  - `lampotilan-nousu`: 209.5 → 210 (rounding up suits a minimum), mistakes 10/105/12570. `parannus-kappale`: 0.92/0.85/0.75/0.61 and 1.54/1.52/1.49/1.51, from true angles 19.5/25.4/30.7/35.3.
  - Older activities: 2.29 %, 24.67 N/m, −275.1 °C, 14 m, 0.24 g/cm³.
- s9: slope −2.30 (least-squares fit −2.30, 4.522), E 4.52, 1.8 Ω, 27.8 % / 21.7 %, 3.62 V. The circuit figure matches the text.
- s10: the data follow n = 1.49 plus a 2° offset (15.3…41.1). The offset adds to both readings, because the rays are on opposite sides of the normal. 1.451 (range 1.37–1.54), 30.9°, 2.40 %/0.318 % (extreme values 2.39/0.314), 1.478, 2.6 %/0.8 %.
- s1–s8 recomputed again: s3 9.695 ± 0.872; s4 fit 4.020/0.103, 9.84, r 2.49 cm, row values 8.9/9.6; s5 2677 ± 78; s6 origin fit 0.1205 → 4.15, μ₀ ≥ 0.43, 10.25 %, 3.78, 0.39; s7 0.2152 ± 0.005, 14 %; s8 1963 m⁻¹, 4.9 A, 3 %/0.6 %. Points add up (practice.py check OK).
- Every choice item has one correct option, and its distractor feedback is right. Drawing table, conclusion and reliability rules are within FY1–FY8 scope. No energy "into heat".
