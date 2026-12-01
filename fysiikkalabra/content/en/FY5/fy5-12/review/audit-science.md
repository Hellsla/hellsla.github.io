VERDICT: PASS
CONTENT-HASH: 35ff25f1d4829870

## Blocking

## Polish
- inquiry.json:556 (johtopaatos model) — says the maxima of experiment 1 were at path differences "$0$, $2.0\,\text{cm}$ or $4.0\,\text{cm}$", but at $x = 7.4\,\text{cm}$ the readout shows $\Delta s = 3.99\,\text{cm}$ ($\tfrac{\Delta s}{\lambda} = 2.00$). This is fine as a rounded value, but "about $4.0\,\text{cm}$" would match what the student sees. Minor.
- lesson.md:113 (superposition) — the principle is stated without the condition that the medium responds linearly (small displacements). This is a fair simplification at this level (C), so it is not a finding. One clause could be added if the course later uses large-amplitude cases.

## Checked
- All numbers recomputed in one script with my own formulas: worked example λ = 0.500 m, Δs = 1.25 m, ratio 2.5, destructive; review item 0.68 m (distractors 1.47 m and 170 000 m, with the right unit arguments); transfer task 1000 Hz, mistake values 2000 Hz and 32.9 Hz; check 2 gives 4.0 mm; the error-spotting ratio is 1; the pause question gives 1.0 cm.
- Simulation model values: experiment 1 x = 0, 1.4, 3.0, 4.9, 7.4 cm gives Δs = 0, 0.97, 2.00, 3.02, 3.99 cm and A_P = 2.0, 0.09, 2.0, 0.07, 2.0 mm; the 360-sample maximum agrees with 2A|cos(πΔs/λ)|. Experiment 2 at λ = 1, 2, 4 cm gives ratios 2, 1, 0.5 and A_P = 2, 2, 0 mm, with f = 20, 10, 5 Hz.
- Both experiments isolate their varied parameter (d and λ locked, or d and x locked); simState gives ds, ratio, AP and f; the slider steps reach every value the experiments ask for.
- sim.js implements the lesson's model: in-phase point sources with no distance decay (stated in "Assumptions of the model"), a superposed colour map, and A_P that emerges from the sum. The nodal hyperbolas use a = (n+½)λ/2 and c = d/2, correctly. The labels are localized in the 1280 px capture.
- Every prediction, check and error-spotting item has exactly one correct option, and each distractor's feedback gives the right physics. The Fourier question correctly separates the spectrum from time order and from averaging.
- The interference conditions, the path-difference definition, n = 0 on the perpendicular bisector, |Δs| ≤ d, the line spacing as λ changes and the energy redistribution agree across the theory, glossary, summary, exit ticket and model answers.
- Pulse figure: the cases on the same side and on opposite sides, the meeting and the directions after the meeting are all correct.
- Pattern figure with d = 2λ: 3 constructive lines and 4 nodal lines at angles consistent with sin θ = Δs/d. The ripple model image is consistent with d ≈ 3λ.
- Fourier figure: amplitudes 1 : 1/3 : 1/5 and periods 250, 83 and 50 px. The frequency axis is linear (220/660/1100). The sum curve matches the computed sum (47.5 px at x = 80).
- "Conditions" figure: the in-phase sum has double amplitude and the antiphase sum is zero. The figure is in scope (FY5 interference; Fourier is optional, as the slot specifies).

## Scores
- Dimension 1 (physics correctness): 5. Every claim, number, figure and simulation value checks out, and the model's limits are stated.
- Dimension 6, physics consistency: 5. Theory, glossary, inquiry feedback, model answers and exit ticket state the same conditions in the same terms.
- Findings: both Polish items are Minor; there is no A or B finding.
