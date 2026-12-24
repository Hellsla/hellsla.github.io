VERDICT: PASS
CONTENT-HASH: 48045d2aa0f0d474

Delta review 2026-12-24 against #2039 (8255b78357): tolerances of s5 a and s8 d, the accepted range of s5 a, and d in Hubble's law in unit.md; the rest not re-judged.

## Blocking
None.

## Polish
- Slides (`kalvot.json` line 130, `lessons/units/fy9-moderni/kalvot_figures.py` line 34) still show $I = I_0 e^{-\mu x}$; the unit now uses $d$ (carried over from the previous report).

## Checked
- s5 a recomputed: own least-squares line through ln(N − 5) for all 11 points gives 153.07 s; end points 150.8 s. Field and rubric now both take 150–156 s: 150, 151, 153 and 156 accepted; 157.1 s (background not subtracted, own fit 157.08) is "close", 166 wrong.
- The "other pair of points" line: all pairs at least 210 s apart were tried. Those the new range leaves out (e.g. 0 and 270 s: 160.0 s; 30 and 300 s: 146.2 s) were outside the old range too, so the change rejects no such pair that was accepted before.
- s8 d recomputed: ln(80/3.03)/0.1386 = 23.61 cm. With ±2 %, 23.4 (µ = 0.14), 23.6 and 24 fit; 23 cm, which gives 1.09 mSv, does not. 24 cm gives 0.95 mSv.
- unit.md: "d is the distance of the galaxy" directly after v = H₀d separates it from the shield thickness d; right, and it settles the earlier polish item.
- The changed English lines say what the Finnish says, with the same numbers.
