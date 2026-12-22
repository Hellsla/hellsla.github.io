VERDICT: PASS
CONTENT-HASH: 9c505c0559ea65ef

## Blocking
None.

## Polish
- `pituus-kertoimet` fires when only the area is left unconverted; the feedback could name that.

## Checked
- Round 2. All 600 generated rows (`rutiini.py review`) and every hand test recomputed from my own formulas with exact decimals (`/tmp/claude-0/s/042844630343/scratchpad/sciA/recomp2full.py`): 0 mismatches in answers, keys, significant figures or error values.
- `physics_phrases.py` on fi, en and fi-easy: 0 findings.
- What changed: the situation now states 1 µΩ·m = 10⁻⁶ Ω·m, in all six contexts and three languages. It is right and agrees with the conversion step.
- R = ρl/A and l = RA/ρ; the factors 10⁻⁶ cancel. Resistivities 0,017, 0,027 and 0,50 µΩ·m match real copper, aluminium and constantan.
- Ranges are realistic: R 0,0057–3,5 Ω, l 0,52–99 m.
- Hash 9c505c0559ea65ef at the start and the end.
