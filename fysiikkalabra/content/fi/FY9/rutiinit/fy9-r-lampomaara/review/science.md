VERDICT: PASS
CONTENT-HASH: 0334d84a02375f5e

## Blocking
None.

## Polish
- `lampomaara-m`, Järkevyys (fi, en, fi-easy): "alle kilogramma tai muutama kilogramma vettä". The constraint `vastaus < 1000` keeps every answer under 1 kg (largest 976 g), so the "muutama kilogramma" half never applies. "alle kilogramma vettä" is enough.
- `lampomaara-vesi-g` / `kylpy`: "Lasten pesuvettä" of 100–500 g, i.e. 1–5 dl. That is plausible for hand or face washing but small for anything bath-like, and the context id is `kylpy`. A wording such as "pesuvatiin" or "käsienpesuvettä" would fit the mass better.
- The aluminium value 897 J/(kg·K) is the CRC value. Other chapters use 896 or 900, and MAFY gives 0,90 kJ/(kg·K). The guardrails (P9) call this a small difference, so it is not a contradiction.

## Checked
- Recomputed with my own SI formulas: all 16 hand-written tests and all 1200 packet rows (answer and every error value), 0 mismatches. Formulas: Q = cmΔT with c in J/(kg·K) → kJ (÷1000); c in kJ/(kg·K) with m in g (m/1000); ΔT = Q·1000/(cm); m = Q/(cΔT)·1000 g. My checker found no rounding ties among the shown rows (the generator dropped ties). No error value is within 5 % of its answer.
- Error models match their feedback: ei-kilo is the J value (×1000); kerroin-vaarin multiplies by 1000 instead of dividing (×10⁶ for kj, unconverted grams ×1000 for vesi-g); dt-ei-kilo is Q left in kJ (÷1000); m-ei-grammoja is the answer in kg; m-kaanteinen is cΔT/Q·1000. No feedback gives the number.
- Constants: water 4,19 kJ/(kg·K) (guardrails 4190), Cu 385, Fe 449, Al 897 J/(kg·K): all match the tables.
- Magnitudes: kj 2,00–359 kJ; vesi-g 4,27–339 kJ with ΔT ≤ 90 K (water stays liquid); dt 3,89–150 K for metal objects (realistic); m 31,8–976 g of household water. Contexts are realistic.
- sn: every input has 3 significant figures and so does every answer. Trailing zeros (100 g, 150) count as significant per the guardrails.
- The solutions' symbolic steps (formula → conversion → substitution) are correct. The statement that ΔT is the same in K and °C is correct. en and fi-easy keep the same variants, errors and physics claims as fi.
