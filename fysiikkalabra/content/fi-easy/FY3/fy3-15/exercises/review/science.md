VERDICT: PASS
CONTENT-HASH: be150267e5b00378

## Blocking
None.

## Polish
- `exercises/solutions.md:367` (fy3-15-L2-11) — "siirtyy mereen", but the task does not say the plant is cooled by sea water. — Fix: "siirtyy jäähdytysveteen".

## Checked
- L1-10 check line recomputed: 800 − 80 − 400 − 8 = 312 MW; 312/800 = 39 %, inside the lesson's 38–42 % for condensing plants. Answer 400/800 = 50 % unchanged.
- The line now names the quantity and its unit; P_s is the lesson's symbol for electrical power.
- L2-11: 3000 − 1030 − 40 = 1930 MW, 64,3 %; electricity 34 %, about a third.
- L2-12: 4,5 · 10¹³ J = 12,5 GWh; 0,52 · 12,5 = 6,5 GWh; 3,4, 4,8, 7,9, 11,25 and 4,75 GWh right.
- answers.py run: 50, 1930 and 6,5, as in exercises.json; units and tolerances fit.
- L2-10: only the reason prompt's wording changed; the physics is untouched.
- Figure sankey-coal seen rendered, sankey-nuclear judged from its code: widths to scale, the asked condenser value not shown in the nuclear one.
- Hash the same at the start and the end.
