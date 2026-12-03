VERDICT: PASS (no Critical or Major; three Minor)
CONTENT-HASH: 97d5f2025a30c24d (python3 scripts/investigations.py hash fy10-leikkiauto, same at start and end)

# Science audit: fy10-leikkiauto (fi)

Scope: investigation.json, investigation.md, teacher.md, figure captures fig-1…fig-4 (390 px). Recomputed in a scratch
script: the shape of the model-v curve, the slopes in model-v2, a toy-car energy model (incline rolling resistance,
wheel rotation, a horizontal stretch, air drag) fitted as v² = kh + c, and the L-error propagation.

## Critical
None.

## Major
None.

## Minor
1. **investigation.md l. 89–93 and l. 169 (B, missing condition).** $E_k/E_p = k/2g$ holds only when the line passes through the origin. Q4 ("Kuinka suuri osa…") comes right after Q3, which expects an intercept from the horizontal stretch (l. 174). With an intercept, $k/2g$ is the share of each *added* height that shows in the speed, not the share at a given height. In my model k/2g = 0,917, while $v^2/(2gh)$ runs from 0,898 to 0,914 for h = 0,05–0,30 m. The difference is small, but the formula is stated without its condition. Fix: after the formula add "kun suora kulkee origon kautta; jos sillä on vakiotermi, $k/2g$ kertoo kaltevalla osalla näkyvän osuuden".
2. **teacher.md l. 9, and investigation.md l. 89 (6, internal consistency).** teacher.md l. 9 says differences in the extension "johtuvat häviöistä", but l. 10 and investigation.md l. 214 say, correctly, that wheel-rotation energy is not a loss. Adding a load lowers the rotational share (the wheels' moment of inertia stays the same) and so raises k without any loss changing. investigation.md l. 89 also calls the hidden share "häviävä osuus" in the sentence after "myös ilman häviöitä". Fix l. 9: "…johtuvat häviöistä ja pyörien pyörimisen energiasta, joiden osuus voi riippua autosta". Fix l. 89: "Jos nopeudessa näkymätön osuus on sama…".
3. **investigation.md l. 200 and l. 208 vs teacher.md l. 14 (6, consistency between modes).** Johtopäätökset and Raportoi are shown in every mode. They name the model "nopeuden neliö on suoraan verrannollinen lähtökorkeuteen" and ask "miten linearisointi testaa mallia". The independent mode (I) is supposed to derive the model and come up with the linearisation itself (teacher.md l. 14), so these lines give it away. Fix: in the shared text write "mallia, jonka johdit" and "miten valitsemasi akselit testaavat mallia".

## What held
- Model: $mgh = \tfrac12 mv^2 \Rightarrow v = \sqrt{2gh}$, $v^2 = 2gh$, slope 2g in m/s². The model's conditions are stated: release from rest, zero level at the gate, mechanical energy conserved, rotational energy neglected. "Height doubles → speed ×√2" is correct.
- Causes: rolling resistance etc. "muuttaa sisäenergiaksi" (no "lämmöksi"). Rotational KE is counted as part of mechanical energy that does not show in the speed. At a fixed slope the friction work μmg·cotθ·h is ∝ h, so k stays constant (teacher.md l. 1, correct). A change of slope breaks this, as the Suunnittele question implies.
- Intercept: a constant loss on the horizontal stretch gives c < 0 and an h-axis crossing to the right of the origin (model: +1 mm). Measuring the height at a different point of the car shifts h, which gives an intercept but leaves k unchanged. Both are correct.
- Air drag: its work grows like h², so the points bend below the line at large h (model fit residuals confirm). Leaving points out only with a physical reason, and saying so, matches the guardrail on outliers.
- Photogate: v = L/t is a mean speed and is valid on the horizontal part. k ∝ L², so the relative error of k is 2·ΔL/L, and this error is not in the fit's spread. The relative uncertainty of k/2g equals Δk/k. Overlapping intervals are worded "sopusoinnussa, ei todistettu samoiksi" (guardrail).
- Magnitudes: h = 0,1–0,5 m gives v ≈ 1,4–3,1 m/s and t ≈ 3–7 ms for a 1 cm strip, which a photogate can resolve.
- Figures: model-v follows √h within 0,4 px at every point checked. In model-v2 the solid line is less steep than the dashed one (ratio 0,70, k < 2g, as labelled). In the setup figure, h runs from the car's mark at the start to the gate, and L is the strip width, as in the text.
- Teacher misconceptions (g vs 2g, the length along the track as h, pushing the car) are all correct physics.

## Scores
- Dimension 1 (definitions, models, conditions, causality, quantities): 4,5/5. The only gap is the unstated origin condition of k/2g.
- Dimension 6 (internal consistency): 4/5. "häviö" is used for rotational energy, and the shared text gives away the I-mode model.
