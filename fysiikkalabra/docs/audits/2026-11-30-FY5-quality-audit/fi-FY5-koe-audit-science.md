VERDICT: FAIL
CONTENT-HASH: 7b67e96be537b1db

## Blocking
- **Major (A), fy5-k4 b Mallivastaus**: "Pisteet asettuvat lähes suoralle, joten jaksonajan neliö on suoraan verrannollinen pituuteen". The graph is $(l, T^2)$. In the same paragraph the fitted line meets the $T^2$ axis at about $0{,}09\,\text{s}^2$, and part d asks why it misses the origin. A straight line that misses the origin shows a linear dependence, not direct proportionality. $T^2 \propto L = l + r$ holds only for the true length. Fix: "$T^2$ riippuu lineaarisesti langan pituudesta $l$ (mallin mukaan $T^2$ on suoraan verrannollinen heilurin pituuteen $L$)".

## Polish
- **Minor, fy5-k6 a**: $t = 0{,}090\,\text{s}$ has two significant figures, but the answer $333\,\text{m/s}$ has three and the solution gives no reason for that. Either give $3{,}3 \cdot 10^2\,\text{m/s}$, or justify three figures with the $\pm 0{,}002\,\text{s}$ timing resolution. More generally, every calc Vastaus except k2 b leaves out the reason for its number of figures (Lesson form 7, step 6).
- **Minor, fy5-k6 b**: the task asks for "kuvaaja, jonka kulmakerroin on äänen nopeus", and criterion 1 awards that choice of axes. *Hyväksytään myös* also accepts $(t, d)$ and $(2d, t)$, which do not do what the task asks. Say whether criterion 1 is lost in that case.
- **Minor (B), fy5-k1 d Perustelu**: "2,4 on lähempänä lukua 1 kuin lukua 10" is a linear criterion. The conclusion holds here only because $2{,}4 < \sqrt{10}$, and the same criterion would misclassify $4 \cdot 10^{-7}$. Use the exponent: $\lg F \approx -6{,}6$.

## Checked
I recomputed every number in tasks.json, solutions.md and answers.py with my own script. All of them agree within rounding, including k2 checked by moments about A, the k4 least-squares fit (slope 4,016, intercept 0,088, $r$ 2,2 cm), k6 2,89/0,67 %, 12,7 dB, and the k7 doses 200/150/31/9,9 %. Every Osa 1 item has exactly one correct option, and its distractor feedback is right. The figures show the right physics: osc C is $-\sin$, doppler B is correct, the board FBD has the bolt force down and its lengths to scale, and the camera has gravity alone. The 85/2006 values are correct, the scope has no ω, and the rubric sums are correct.

## Scores
Physics correctness 4/5 · Quantitative accuracy 5/5 · Scope 5/5 · Assessment correctness 4/5 · Internal consistency 4/5. Findings: Critical 0, Major 1, Minor 3.
