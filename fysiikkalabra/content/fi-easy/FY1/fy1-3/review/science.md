VERDICT: PASS
CONTENT-HASH: db056ed73f5ee35c

## Blocking
(none)

## Polish
- assets/sims/fy1/fy1-3/sim.js:71 — in 23 of 3640 slider states the shown mean and the shown mean − T differ by 0,001 s, because a tie at 0,0005 s rounds differently (e.g. sat 0,05 s, sys −0,30 s, n = 20: 2,111 s and −0,288 s); no experiment row is affected — optional: compute the shown difference from the rounded mean.

## Checked
- Checked against fi (targeted reads of the translated sources; the physics itself was judged and recomputed in the fi review, hash 3ab2a1910a6d377b).
- Numbers: every number in lesson.md, inquiry.json and exit-ticket.json occurs equally often as in fi.
- inquiry.json: correct options, answers, tolerances, mistake values, initial states, locks and measured keys identical to fi.
- Text read against fi: theory, conditions, misconception, summary and the main tasks make the same claims; the shortened sentences keep every condition (usually, constant error, found cause).
- Simulation strings (lang/fi-easy.json): sliders, mean, half-range and mean − T name the same quantities and units as fi.
- Simulation change: a mean − T that would show as zero is now printed as 0,000 without a sign (all 3640 slider states recomputed: no signed zero left); long ticks now sit under the numbers 1,6…3,2 s. The model is unchanged and matches the text.
- tests/sims/fy1-3.json against c7e0cf7: all 45 old assertions are identical, one is added; nothing was removed or loosened.
