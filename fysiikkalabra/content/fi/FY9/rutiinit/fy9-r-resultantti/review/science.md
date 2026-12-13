VERDICT: FAIL
CONTENT-HASH: d5298fdc4b7272e7

## Blocking
1. **(A, unrealistic context) res-kn `nosturi`: the load accelerates upward at 2.8–39 m/s².** The cable pulls with F1 = 5.0–9.9 kN and the load's weight is F2 = 2.0–3.9 kN, so m = F2/g ≈ 0.20–0.40 t and a = (F1 − F2)/m. Over the 100 nosturi rows, a goes from 2.8 to 38.7 m/s². In 80 rows a > g (the worst is F1 = 9.9 kN, F2 = 2.0 kN, about 4 g). Fix: tie F1 to F2 (e.g. F2 = 5.0–9.9 kN and F1 = F2 + 0.1…1.0 kN, or a constraint `f1 <= 1.1 * f2`), or use a context with no hidden mass, such as the lorry or tractor.

## Polish
- res-tuntematon `laatikko`: the question says "taaksepäin vaikuttavien voimien", but this context speaks of one friction force acting "vasemmalle". A per-context question (or "vastakkaiseen suuntaan vaikuttavan voiman") would read cleanly.
- fi-easy step 7 heading `**Onko järkevä?.**` has a stray full stop.

## Checked
- I recomputed all 20 hand-computed tests (exact differences and sums): all agree, including the boundaries 40 − 29 = 11, 99 − 10 = 89, 4.0 − 2.9 = 1.1 kN and 49 + 49 = 98.
- All 1200 packet rows: the answers agree with F1 − F2, F1 + F2, F1 − ΣF. The error values agree with their formulas once rounded to 2 sn (e.g. summa 127 is shown as 130). I checked the matching in `rutiini.js`: |127 − 130| ≤ half step (5), so the rounded error values still catch the student's unrounded sum. The feedback is correct and gives no number.
- The collinear sign convention is stated in every opposite-force context ("Valitaan voiman F1 suunta positiiviseksi"). The question asks for the magnitude, F2 is used as a magnitude, and ΣF = F1 − F2 > 0 in every row. The direction is "suuremman voiman suuntainen". res-sama states "Muut voimat kumoavat toisensa" and asks for these two forces only, which is fine.
- The other contexts' magnitudes are plausible.
- Texts: seven steps, the same contexts and placeholders in fi, en and fi-easy, numbers with units in LaTeX, the situation first and the question last, and the "tarkka" check suits integer or one-decimal exact differences. `rutiini_sivu.py check` is ok.
