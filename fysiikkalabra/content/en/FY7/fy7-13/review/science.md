VERDICT: PASS
CONTENT-HASH: 4b005862b329dc6a

## Blocking

## Polish
- inquiry.json:27 (kertaus-interferenssi) — the recap says "slits in the foil", but the lesson calls it a "film". — Use "film".

## Checked
- Round 1 finding is fixed. The `geometry` aria-label now puts Δs on the upper slit's ray, which matches fy7-13-fig-6-390.png (the rays go downward) and the Finnish wording.
- sim.js: d = 1 mm : N, kλ < d (strict), x = L tan θ, on screen when |x| ≤ 0.90 m, 160 px/m. Only the drawing changed. The en capture (θ₁ = 11.24°, x₁ = 19.9 cm, θ₂ = 22.95°, x₂ = 42.4 cm, 11 maxima, 7 on the screen) is correct.
- The extra captures (N = 1000, L = 2 m): the off-screen rays are faint and symmetric and never reach the screen. Nothing misleading.
- The sim's assumptions box states its limits: perpendicular incidence, one wavelength, brightness only illustrative, slit width left out, model values.
- One script recomputed every number and all of them match:
  - Text and figures: 14.5°; d : λ = 2.56, so 5 maxima; 18.61° and 33.7 cm; white light 6.89° and 12.12°, orders 2 and 3 overlap (24.8° > 21.1°); worked example 11.20° and 647 nm (660 nm with the tangent).
  - Experiments: 1 gives 11.24/22.95/40.54° with d sin θ₁ = 650 nm (tangent mistake 705.9); 2 gives 15.66/18.61/22.95° (tangent mistake 17.70°); 3 gives x₂ = 84.7 cm.
  - Assessment items: measurement 532.7 nm, range 529.7–535.7 nm (k = 1: 526.0–535.9 nm), mistakes 1065/932/562; Find the error 0.022°; DVD 61.45° (CD 23.97°, tangent 41.30°, sin = 1.76 for k = 2); sodium 36.09° (k = 1: 17.13°); exit ticket 4.00 µm.
- Each experiment varies one parameter and locks the other two, and its measured keys are in simState.
- Exactly one option is correct in each item. Every distractor's feedback names the real mechanism (path difference, prism versus grating, a narrow slit widens the pattern).
- Conditions are stated where each law is used: perpendicular incidence and screen, kλ < d, sine versus tangent, coherence, slit width left out of the pattern figure.
- The theory, summary, misconception, model answers and exit ticket agree, and the content is within FY7 scope.
- The hash was 4b005862b329dc6a at the start and at the end.
