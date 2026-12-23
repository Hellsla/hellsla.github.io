VERDICT: PASS
CONTENT-HASH: 02af8cee349cf80a

## Blocking
None.

## Polish
- solutions.md L1-06 Mallivastaus (line 143) — still says "yksinkertainen säteilytasapainomalli" and "efektiivinen säteilylämpötila", while the option's feedback now explains -18 °C in plain words; use the same sentence (same number and claim, so consistent).
- solutions.md fy2-8-L2-12 Periaate — "lämmöksi" could be "lämpöenergiaksi" (carried from the previous report, outside this diff).

## Checked
- Delta: L1-06 (options, feedback), L1-08 (new task), the Järkevyys row on Fingrid's emission estimate, answers.py.
- L1-08: equal emissions give E = 820 · 1 / 12 = 68,3 kWh → 68 kWh; symbolic first; check 12 · 68 = 816 g ≈ 820 g; answer, unit, tolerance and answers.py agree. Both factors are life-cycle values, so the comparison is fair.
- L1-06: the three rewritten distractors are false, their feedback still fits, one correct option; the figure descriptions match the new texts.
- The -18 °C sentence is right (recomputed -18,6 °C with albedo 0,30).
- Järkevyys: 820 · 10 = 8200 g against 150 g; dropping the ratio is right, because a life-cycle factor and Fingrid's estimate have different boundaries.
- Hash 02af8cee349cf80a at the start and at the end.
