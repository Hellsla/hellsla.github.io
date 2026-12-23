VERDICT: PASS
CONTENT-HASH: 242a25d3bed560db

## Blocking
None.

## Polish
- Carried over, not changed this round: ty-p / rengas, $n=3{,}00\ldots4{,}00\,\text{mol}$ gives a total pressure of 211–366 kPa (median 275 kPa, about 175 kPa gauge). The low end is an underinflated tyre. $n\approx3{,}5\ldots4{,}2$ would centre it near 320 kPa.

## Checked
- Round 3, scoped to the diff since the passed version (9fe54dfb6e00d3d6). `rutiini-hash` was the same at the start and the end: 242a25d3bed560db.
- The diff is one line in each of ty-p and ty-v, in fi, fi-easy and en: the numerator of the substitution step is now three `gathered` rows ($n$, $\cdot R$, $\cdot T$). With the `gathered` wrapper removed, each file equals the previous version apart from spaces, so no value, unit, range, error or text changed.
- Physics: the second and third rows start with a multiplication dot, so the numerator still reads as the one product $nRT$, with units mol · J/(mol·K) · K = J. The denominators ($V$ in m³, $p$ in Pa) and the stated results (Pa → kPa, m³ → L) are unchanged and right.
- The changed formulas are identical in the three files apart from the decimal comma or point.
- LaTeX: all six changed formulas render in the site's own KaTeX with sample values, strict mode, no errors. The rendered width at 360 px was not measured in this review.
- Spot values: $3{,}50\cdot8{,}31\cdot290/0{,}0300\,\text{Pa}=281\,\text{kPa}$; $0{,}0200\cdot8{,}31\cdot290/105\,000\,\text{m}^{3}=0{,}459\,\text{L}$.
- Findings of the previous round still hold, as their content is untouched: the 900 recomputed rows (0 mismatches; not rerun this round), the pumppu and rengas contexts, and the $101\,\text{kPa}/p$ scaling in step 7.
