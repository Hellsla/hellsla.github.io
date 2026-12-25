VERDICT: FAIL
CONTENT-HASH: 16d6cc0d8fd5fac4

## Blocking
- [Critical] content/fi/FY3/koe/solutions.md:247–251, fy3-k4 d Mallivastaus (stage-osa-2-390-23) — the round 1 finding is not fixed: the rows Q₁ and Q₃ are still cut off at the card's right edge at 390 px, and "≈ 8 kJ" and "≈ 78 kJ" do not show — the student cannot read two of the three values behind the total of 250 kJ — adding the symbolic step did not help, because `mathlayout.DISPLAY_STEPS` does not include Mallivastaus, so inline chains there are never split. Replace the three inline formulas with a display block that has one short row per step, e.g. `$$\begin{aligned} Q_1 &= c_\text{j}m\,\Delta T_1 \\ &= 2{,}09\,\tfrac{\text{kJ}}{\text{kg}\cdot\text{K}} \cdot 0{,}50\,\text{kg} \cdot 8{,}0\,\text{K} \\ &\approx 8\,\text{kJ} \end{aligned}$$` (likewise Q₂, Q₃), do the same in the other language versions, and check the capture at 360 and 390 px.

## Polish
- [Minor] fy3-k6 e Mallivastaus (carried over, source unchanged) — the closing conclusion sits inside the third bullet — make it its own paragraph after the list.
- [Minor] Osa headings (#105) — the rule line starts in lowercase ("vastaa 1 tehtävään…") — write "Vastaa".

## Checked
- Re-check of round 1 fixes: stage-osa-2-390-23 at full size (k4 d).
- contact-9 (#97–#108): changed k5 c statement, k4 and k5 model answers, k6 opening; no other clipping seen there.
- Other changed rubric sentences were read in the diff only; unchanged pages not re-inspected.

## Scores
illustrations 4 · typography 3 · Finnish 4 · accessibility 3
