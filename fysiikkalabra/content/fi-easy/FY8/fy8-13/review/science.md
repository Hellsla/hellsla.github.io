VERDICT: PASS
CONTENT-HASH: edb80033f05cd72e

## Blocking

## Polish
- inquiry.json:133 (simulaatio.text, calc) and sim.js:55 — the sim computes H = Ḣt from the present Ḣ for the whole time, so the "kertyvä annos" falls when the meter is moved afterwards (30 min: 20 µSv at 1,0 m, then 1,25 µSv at 4,0 m); a real accumulated dose never falls. No experiment uses it and the theory states the constant-rate condition — add to calc: "Annos lasketaan niin, että mittari on koko ajan nykyisessä paikassa ja nykyisen suojan takana."
- inquiry.json (ennuste-3 pending) — "Teoriatiivistelmän kohdan": the stage is now called Teoria — "Teorian kohdan".

## Checked
- Recomputed: worked example 1,67 mGy, 33 mSv, 4,0 mSv; virhe 1,2 mSv; siirto 12,5 µSv and mistakes 37,5, 25, 50, 750; check 2 5,0 cm.
- Radon arithmetic: 4/5,9 = 68 %, 5,1/5,9 = 86 %; decay share in 5 s about 10⁻⁵.
- ICRP 103 factors sum to 1; w_R values right; D, H_T and H_E kept apart and their limits stated.
- Simulation run in the browser: 40, 10, 4,44, 2,5 µSv/h at 1–4 m; 20, 10, 5, 1,25 µSv/h behind 6, 12, 18, 30 mm, as feedback and model answer say; each experiment varies one parameter.
- Model box states: no air absorption, no scattered photons, no background, 2D picture not a count.
- Figures 2–5 and the concrete graph viewed: bars and curves to scale, 1 : 1/4 : 1/9, half-value points right.
- Every choice has one correct option; distractor feedback right; exit ticket agrees with the theory.
- Not checked from sources: STUK averages and regulation numbers.
- Hash the same at the start and the end.
