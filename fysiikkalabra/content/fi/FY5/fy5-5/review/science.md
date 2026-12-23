VERDICT: FAIL
CONTENT-HASH: a50a4e297c880c85

## Blocking
- lesson.md:220 (Esimerkki, Järkevyys) — **A**, wrong cause: "Kuun kiihtyvyys on silti vain … 2,7·10⁻³ m/s², koska Kuun massa on suuri". The Moon's mass cancels (a = γM/r²): a lighter Moon there would accelerate equally. This contradicts the lesson's own result (inquiry.json `johtopaatos`: "kappaleen kiihtyvyys ei riipu sen omasta massasta"; exit ticket 2). The real cause is the distance — fix: e.g. "… Kuun kiihtyvyys on silti vain $a = \tfrac{F}{m} = \gamma \tfrac{M}{r^2} \approx 2{,}7 \cdot 10^{-3}\,\text{m/s}^2$, koska Kuu on kaukana Maasta. Kuun oma massa supistuu pois."

## Polish
- inquiry.json:115 (howto) — at large r both accelerations are drawn at the minimum length: with m₁ = 1 t, m₂ = 10 t, r = 10 m the arrows are equal although a₁ = 6,67 and a₂ = 0,667 nm/s². "Samanväriset nuolet ovat aina samassa mittakaavassa" does not hold there — fix: add that shortest arrows cannot be compared; use the numbers.
- inquiry.json:115 (howto) — the force arrow's length depends only on r: in koe 1 it stays the same while F grows from 83,4 to 417 µN, and only the scale bar changes — fix: tell the student to read F from the numbers when a mass changes.
- sim.js, `record` — "Aseta alkutila" of koe 2 leaves an extra graph point at r = 4 m, which the student never chose — fix: clear the points after the initial state is set.
- lesson.md:14 (figure vuorovaikutus) — the arrows are equal from the centres (310 and 315 px), but the red F₁ merges into the red apple, so it looks about 15 % shorter — fix: mark the apple's centre or draw the arrow visibly over it.
- lesson.md:120, inquiry.json:356 — field strength is called deepening, yet the level 1 exercises are said to use its formula — fix: say that those tasks are deepening.

## Checked
- All numbers of the text, table, inquiry and exit ticket recomputed: all agree.
- Worked example 1,986·10²⁰ N; Moon test 2,724 and 2,698 mm/s²; transfer 2642 km; check 2 9,0 N.
- Sim run at 1280 and 390 px in eight states: F₁, F₂, a₁, a₂ and F·r² match F = γm₁m₂/r².
- Experiments isolate the varied parameter; feedback values match; one correct option each.
- Graph points and the planet arrows (pixels) are to scale; force directions and third-law pairs are right.
- The law's conditions are stated.
