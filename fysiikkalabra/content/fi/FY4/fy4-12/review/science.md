VERDICT: PASS
CONTENT-HASH: 2d551ec7ad09de85

## Blocking

## Polish
- lesson.md, theory after the "kaava" figure, and inquiry.json `contribution` — "Kun takana oleva lähtee hitaampana, etumatka on suurimmillaan…" lacks the summary's condition "ja kiihtyy lopulta nopeammaksi"; the example around it supplies it.
- lesson.md, Yleinen virhekäsitys — "Kohtaamisen näkee vain (t,x)-kuvaajasta" is stricter than the theory, which finds the overtaking from equal areas in the (t,v) graph — e.g. "Viivojen leikkauspiste on kohtaaminen vain (t,x)-kuvaajassa".
- sim.js — the comment describing the cyclist now stands above `busShape`; move it to `cycleShape`.

## Checked
- Simulation change: case 5 draws a bus (A) and a runner (B), as the case's name, the howto and exp-3 say. Drawing only: `pos`, `vel`, `meetings`, `simState` and the adapter are unchanged. Wheels and legs follow the distance.
- Driven in the browser: case 5 gives x_B − x_A = −5, +1, +1, −1,5 m at 0, 2, 6, 7 s and 0, 1, 1, 2 meetings; case 1 meets at 10 s, 50 m; case 2 at 5 s, 35 m; case 3 has a gap of 25 m at 3 s and meets at 8 s, 64 m, 16 m/s; case 4 never meets.
- All numbers recomputed: 12 s and 36 m; 6,0 s and 36 m; areas 9 m; worked example 8,0 s, 64 m, −2,0 s; runner 1,55 and 6,45 s; siirto 24 m/s; check-2 6,0 s with its mistakes.
- Figures' points against their scales; "ylempänä" follows the guardrail with the direction condition.
- Every choice has exactly one correct option and right feedback.
- Hash the same at the start and the end.
