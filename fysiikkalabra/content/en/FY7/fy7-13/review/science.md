VERDICT: FAIL
CONTENT-HASH: e6a3428cb97fd555

## Blocking
- lesson.md:127 (figure `geometry`, aria-label) — A: the label says the perpendicular from the lower slit "separates off the extra distance of the lower ray". In the figure (fy7-13-fig-6-390.png) the rays go downward, and the extra path Δs lies on the upper slit's ray, between the upper slit and the foot of the perpendicular. The Finnish and fi-easy labels say this correctly. A screen-reader user gets the wrong ray as the longer one. — Write "separates off the extra distance of the upper ray".

## Polish
- inquiry.json:27 — the recap says "slits in the foil", but the hook, the lesson and the figure call it a "film". — Use "film".

## Checked
- sim.js diff vs origin/main: only the drawing changed (gradients, beam glow, spot halo). `state()`, `x = L tan θ`, the on-screen test, the 160 px/m scale and `simState` are unchanged. The inner `sg` (±1) shadows the gradient `sg`, so rays still go to both sides.
- Off-screen rays now end at `(p.__H || 400) − 14`, the canvas edge at 400 or 450 px. The extra after-change captures show the lower rays matching the upper ones on a phone, and the rays never reach the screen line.
- en sim capture (390 px): d = 3.333 µm, θ₁ = 11.24°, x₁ = 19.9 cm, θ₂ = 22.95°, x₂ = 42.4 cm, 11 maxima of which 7 on the screen. I recomputed these: spots at 0, ±19.9, ±42.4 and ±72.1 cm. The decimal point and the English labels are right.
- The sim's assumptions box gives its limits: perpendicular incidence, one wavelength, brightness only illustrative, slit width left out, values from the model.
- One script recomputed every number in the English text and inquiry and all of them match: 14.5°; 2.56 → five maxima; 18.6° and 33.7 cm; 6.9° and 12.1°; orders 2 and 3 overlap (24.8° > 21.1°); worked example 11.20°, 647 nm, 660 nm with the tangent; experiment 1 11.24/22.95/40.54° and 650 nm (the tangent mistake gives 705.9); experiment 2 15.66/18.61/22.95° (mistake 17.70°); measurement 533 ± 3 nm, k = 1 526–536 nm, mistakes 1065/932/562; error-spotting 0.022°; DVD 61.45° (CD 23.97°, tangent 41.3°, k = 2 impossible); sodium 36.09°; exit 4.00 µm.
- Experiments lock the right parameters, and theta1, x1 and x2 exist in simState. At 2.00 m, x₂ = 84.7 cm still lands on the screen.
- Each prediction and choice has exactly one correct option, and every distractor's feedback names the actual mechanism.
- The English text agrees with the Finnish physics. The conditions are stated: perpendicular incidence, a perpendicular screen, kλ < d, and when the small-angle approximation fails.
- Hash e6a3428cb97fd555 at the start and at the end.
