VERDICT: PASS
CONTENT-HASH: f01c530f33a1d003

## Blocking

## Polish
- inquiry.json, `tarkistus-2` solution — the thickness is said to be readable to about 0,5 cm, but the tolerance 0.06 accepts only 5,0 ± 0,3 cm — say "noin 0,2 cm:n tarkkuudella" (the grid is 1 cm).
- inquiry.json:216, `johtopaatos` model — "Etäisyys vaikuttaa siis neliöllisesti" does not give the direction — "annosnopeus on kääntäen verrannollinen etäisyyden neliöön".
- lesson.md:28 — 5,1 of 5,9 mSv is 86 %, the text says "noin 85 %" — "noin 86 %" (optional).

## Checked
- Whole lesson, inquiry, exit ticket, sim-spec and sim.js read.
- Recomputed: worked example 4,0 mSv; error task 1,2 mSv; transfer 12,5 µSv and its mistake values 37,5, 25, 50 and 750; concrete 2,5 µSv/h at 25 cm; radon share per breath 1·10⁻⁵; 1 Gy warms water 0,00024 K.
- Tissue weighting factors are ICRP 103 and sum to 1; w_R 1, 1, 20 and 2,5–20 right; effective dose is limited to small doses and an average person throughout.
- Dose sources 4,0 + 1,1 + 0,8 = 5,9 mSv agree in text, table, figure, feedback and summary.
- Simulation run through its adapter: 40, 10, 4,44, 2,50 µSv/h at 1, 2, 3, 4 m; 20, 10, 5, 1,25 behind 6, 12, 18, 30 mm; 5,0 µSv in 30 min at 2 m. All as in the texts.
- Each experiment varies one parameter with the others locked; the model box says no air absorption, scatter or background, and that the picture is two-dimensional.
- Figures viewed: sources, weighting, inverse square, shield curve and concrete curve carry the right numbers and are to scale where they say so.
- Every choice has one correct option; every wrong option's feedback is right.
- Hash the same at the start and the end.
