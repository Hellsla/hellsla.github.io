VERDICT: FAIL
CONTENT-HASH: 724aee60974b4226

## Blocking
1. **tyo-cm3-ei-muunnoksia feedback gives the answer.** "Tulos on tuhatkertainen … tulon kerroin on yhteensä $0{,}001$" (fi, en, fi-easy) turns the wrong value into the right one with no physics. Name the two missing conversions only.

## Polish
- tyo-cm3 step 7: "vain joulen tai muutaman kymmenen joulen työn". The manta context reaches $800\,\text{kPa}\cdot200\,\text{cm}^{3}=160\,\text{J}$. Write "joulesta noin sataan jouleen".
- tyo-dv step 7: "tulos on samassa suhteessa" is vague. Better: "suoraan verrannollinen työhön ja kääntäen paineeseen".
- moottori: in an engine cylinder the pressure is not constant. The text does state "vakiopaineessa", so this is C; a note "keskimääräinen paine" would be more honest.

## Checked
- `rutiini-hash` was the same at the start and the end: 724aee60974b4226.
- All 20 tests recomputed ($p\cdot10^{3}\cdot\Delta V\cdot k$ with k = 10⁻³ for L, 1 for m³, 10⁻⁶ for cm³, divided by 10³ for kJ; $\Delta V=W/(p\cdot10^{3})\cdot10^{3}$): all agree.
- All 1 200 rows and all error values recomputed: 0 mismatches. Error ratios match their feedback: ei-litroja 10³, ei-kilopascaleja 10⁻³, joulina 10³, cm3-ei-muunnoksia 10³, kuutiokerroin 10⁴ (0,01 m³ in place of 10⁻⁶ gives ×10⁴, correct), dv errors 10³ and 10⁻³; jako is far off.
- Contexts are realistic: balloon 101–110 kPa and 1–5 L, steam 400–900 kPa and up to 0,9 m³, hot-air balloon at 101 kPa and 1–9 m³, syringe 10–50 cm³. Sign: "kaasun tekemä työ" on expansion is positive, consistent.
- 7 steps, three languages, all error texts. `physics_phrases.py`: 0 hits.
