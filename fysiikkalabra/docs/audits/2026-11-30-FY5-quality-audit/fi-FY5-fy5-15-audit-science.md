VERDICT: PASS
CONTENT-HASH: 9054ba69aea437c8

## Blocking

## Polish
- inquiry.json tarkistus-1, correct option — "eli juuri ja juuri kuultava" has no condition, but the theory itself says the threshold depends on frequency and on the person, and a meter in an anechoic room reads sound pressure level. The feedback names $1000\,\text{Hz}$; the option does not. Fix: "…kuulokynnyksen suuruinen (noin $1000\,\text{Hz}$:llä juuri ja juuri kuultava)". Minor, C/B border.
- lesson.md Esimerkki, Järkevyys — "kaiutin muuttaa ääneksi tyypillisesti vain noin $1\,\%$ sähkötehostaan" is right for cone drivers, but horn-loaded PA towers are often several per cent. "Satoja watteja" still holds. Fix (optional): "noin $1$–$5\,\%$". Minor.

## Checked
- One script recomputed every number: koe 1 (0,995/0,249 mW/m², 90,0/84,0/77,9 dB), koe 2 (93,0/96,0/100,0 dB), the worked example ($3{,}98\cdot10^{-3}\,\text{W/m}^2$, $5{,}00\,\text{W}$, $10^{0{,}1}=1{,}26$ behind "neljänneksellä"), the sums (83,0 dB; $1{,}1\cdot10^{-5}\,\text{W/m}^2$ and 70,4 dB), siirto (0,969 dB; mistakes 3,0 and 1,76), virhe ($3{,}16\cdot10^{-6}$, 8,1 dB), tarkistus-2 (100), exit (84,8 dB). They match lesson-answers.py and the text.
- Loudness claims hold: 6 dB gives $2^{-0{,}6}=0{,}66$ ("kolmanneksen hiljaisempi"), and 20 dB about 4×.
- The kuvaaja figure is to scale. P = 12,6 mW gives 90,0/84,0/78,0/71,9 dB. Pixel scales are 39 px/m and 3,06 px/dB, and four polyline points recomputed lie on the curve. The summa bars are to scale (100/200 px; 160/166 px from 0 dB). The asteikko figure pairs each dB value with the right power of ten.
- In the kartio picture, the cone's four rays pass through the corners of all three squares. The sides are 1:2:3, so the areas are 1, 4 and 9 cells.
- sim.js uses $I = NP/(4\pi r^2)$ and $L = 10\lg(I/I_0)$. simState gives `ImW` and `L` at P = 50 mW, r = 2 m. Its range is 53–109 dB, inside the graph's clamp. The arcs' pace is called a picture only, and the model box states its limits (one point, independent sources, no reflection or absorption, coherent sources would interfere).
- Koe 1 locks P and N, and koe 2 locks P and r, so each experiment isolates its one varied parameter.
- Exactly one option is correct in kertaus, ennuste-1, ennuste-2, virhe and tarkistus-1, and every distractor's feedback gives the right reason.
- Conditions are stated where each rule is used: free field for SPL ≈ intensity level, point source for $4\pi r^2$, independent sources for adding intensities, and coherent sources excluded.
- The scope is FY5 "äänen intensiteettitaso", and logarithms are explained at the level the lesson needs.

## Scores
- Dimension 1 (scientific correctness): 5. Every number, figure and simulation value recomputes exactly, and conditions are stated where each law is used.
- Dimension 6, physics consistency: 5. Theory, summary, sim boxes, feedback, model answers and the exit ticket say the same thing about $I_0$, 3/6/10 dB and adding intensities.
- Findings: both Polish items are Minor. There is no Critical or Major finding.
