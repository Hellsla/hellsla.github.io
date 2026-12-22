VERDICT: PASS
CONTENT-HASH: 469e4c6185aa4756

## Blocking

None.

## Polish

- `led-kuva`: the solution says the given values have three figures but writes f₁ = 4,6·10¹⁴ Hz and Δf = 2,4·10¹⁴ Hz. Write 4,60, 7,00 and 2,40. No effect on checking: the answer rounded to two figures is accepted in all 126 rows.

## Checked

- 8 hand tests and all 369 rows recomputed with my own code: answers and every error value match, and the shown substitutions give the stored answers.
- Figure `rutiini-led.png` measured from its pixels: the line passes (4.6; 1.80 V) and (7.0; 2.80 V), both on grid crossings; small squares are 0.2·10¹⁴ Hz and 0.1 V; the axes start at 4 and 1.5. All U values (1.75–3.00 V) lie on the drawn line.
- Slope 4.17·10⁻¹⁵ V/Hz, close to h/e = 4.14·10⁻¹⁵; the line meets f = 0 at −0.12 V, so "ei kulje origon kautta" is true.
- `led-pikkuruutu` is 4 plus half of the true distance, `led-akselin-alku` the distance from 4: both feedbacks name the slip. `led-ei-nm` and `led-kaanteinen` likewise.
- `led-kuva` answers 401–669 nm are visible light. eU_k = hc/λ is presented as an estimate in the question and the solution. U_k as in fy8-6.
- fi, en and fi-easy agree. `rutiini.py check` ok.
