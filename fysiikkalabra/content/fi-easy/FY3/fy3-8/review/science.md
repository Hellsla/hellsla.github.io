VERDICT: PASS
CONTENT-HASH: 1a032e8a070e9e7d

## Blocking

## Polish
- inquiry.json:olomuodot — the table's ΔV values use the 20 °C coefficients but do not say the 10 K rise starts at 20 °C (water's γ grows quickly with temperature; the lesson itself says the table values hold only near 20 °C) — add "20 °C:sta" to the sentence "kun sen lämpötila nousee 10 K".
- inquiry.json:exp-2 — the measured key `rel` is a bare fraction (0,0006), while pred-2's feedback and the sim readout give 0,0600 % — label the column "Δl/l₀ (ei yksikköä)" or say in the intro that 0,0006 = 0,060 %, so the student can match the two.
- lesson.md:141 and inquiry.json:check-3 model — why the gas expands is given only as "lähes vapaita" hiukkaset. One causal clause would help: the faster particles push the surroundings harder, so at constant pressure the gas expands. This is a fair FY3 simplification (C), not an error.
- inquiry.json:johtopaatos model — "Δl = 6,0 mm" next to "12,0 mm"; write 6,00 mm, as pred-1's feedback does.

## Checked
- I recomputed every number in one script: worked example 86,4 mm → 87 mm (rounded up for a minimum, 2 s.f., 0,072 %); pred-1 and pred-2 6,00/12,0 mm and 0,0600 %; olomuodot 0,36/2,1/11/34 cm³; virhe 27,9 mm vs 1,84 mm (×15, 0,7 %); siirto 44 mm, mistakes 0,044 and 110, glass ratio ≈ 41 and 43 mm with glass; check-2 23, mistakes 46 and 15,3, second column 23; exit ticket 21 mm; air/steel γ ≈ 94 ("noin sata").
- Formulas: l = l₀(1+αΔT), V = V₀(1+γΔT), γ ≈ 3α for small changes. The conditions are stated (about 100 K for solids; liquids only near 20 °C; gases at constant pressure; air γ = 3,4·10⁻³ ≈ 1/293 K). This matches the guardrails.
- Mechanism: the asymmetric interaction explains expansion (repulsion close up, slowly weakening attraction). Cem's symmetric-vibration distractor is rightly wrong, the caloric distractor is refuted, and the particles do not grow. Consistent across theory, glossary, pred-3, check-3 and the summary.
- Water anomaly (densest at 4 °C, lake freezes from the top, ice floats) is correct in the theory, the misconception section and check-1 with all its feedback.
- Hole expands: correct option and the four option figures checked (the oval and same-size figures are wrong for the intended reason only).
- Sim: ΔL = αL₀(T−20), rel = αΔT, ×100 drawing, amplitude ∝ √T (absolute temperature). The model box says that the spacing is set from the formula and that the symmetric vibration does not show the cause. The claim "alle 0,3 %" holds (max 0,23 %). The chart scale is right (Al 23 mm at L₀ = 10 m, 120 °C).
- exp-1 locks material and L₀ and varies T; exp-2 locks material and T and varies L₀. simState holds dT, dL (m) and rel.
- Every prediction has exactly one correct option, and every distractor's feedback is right. The hook's direction (teeth interlock more in heat) is right.
- Scope: within the FY3 central content "lämpölaajeneminen"; gas expansion at constant pressure only, with Boyle's law deferred to its own chapter.
- The kertaus ΔT sign and the cancelling of the +273,15 conversion are correct.
