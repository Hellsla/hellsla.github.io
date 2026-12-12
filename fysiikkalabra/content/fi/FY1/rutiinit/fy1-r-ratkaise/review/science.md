VERDICT: FAIL
CONTENT-HASH: 44099b192e964299

## Blocking
1. **(A) A metal density no common metal has.** In `tilavuus` and `massa` the `kappale` context is a "Metallikappale" / "metal object" with ρ ∈ [2.00, 9.99] g/cm³. The lightest common structural metal is aluminium (2,70 g/cm³; Mg 1,74 and Be 1,85 sit below the range). The table has 23 rows with a metal at 2.00–2.62 g/cm³ (e.g. `tilavuus#0150` m = 10,0 g, ρ = 2,00; `tilavuus#0298` ρ = 2,04; `massa#0150`, `#0174`, `#0218` ρ = 2,00; `massa#0242` 2,08). Fix: raise the `kappale` lower bound to `2.70`, or rename the context to a solid object ("Kiinteä kappale" / "solid object"; rock and glass are 2,2–3, so 2,00 still works). Any change needs a regenerate and the hand tests rechecked (the tests at r = 2.00 and 2.50 sit below 2.70).

## Polish
- Liquid densities go up to 1,99 g/cm³. Such liquids exist, but common ones stop at about 1,8 (sulfuric acid); `1.85` would be closer.

## Checked
- One script (`/tmp/claude-0/s/677450854640/scratchpad/sci/rk.py`) went through all 1 200 table rows. For each row it computed the answer with my own formulas (V = m/ρ, m = ρV, t = s/v, s = vt), the significant figures from the inputs (minimum), ROUND_HALF_UP rounding and every error value. Every answer and every sn agrees. Error values agree in every row except one, `tilavuus#0133` (410 · 1,15 = 471,5). That was a float artefact in my script: the exact half rounds up to 472, as the generator gives. No error value falls within 5 % of the answer.
- The 20 hand tests, recomputed: all agree.
- Ranges per context (min/max): walker 1,1–1,9 m/s, runner 2,5–6,0 m/s, cyclist 4–10 m/s; times 17–453 s; distances 22–998 m. Realistic; answers < 1000. Trailing-zero values (100, 130, 250) have their last significant digit in the units place, so they are unambiguous under docs/rutiinit.md.
- Error models: m·ρ, ρ/m (= 1/V numerically), ρ/V, s·v, v/s (= 1/t), v/t. Each value comes from the slip its feedback describes, in all three languages.
- Solutions: seven steps, symbols first, units substituted, the back-check is correct. No unit conversions, so no unit-table rows are used. The name "Tiheyden kaava" matches kaavanimet.tsv (fy1-7). v = s/t at steady speed is stated in the context.
- Screenshot fi-360: 2,71 · 36,1 = 97,831 → 97,8 m, correct; nothing clipped.
- Hash at start and end: 44099b192e964299.
