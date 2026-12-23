VERDICT: PASS
CONTENT-HASH: 00a1db0759d36c47

## Blocking

## Polish
- lesson.md:220 — *Yleinen virhekäsitys* ends "Ne alkavat liikkua kaikkialla piirissä yhtä aikaa", but the theory ("Muutos ei kuitenkaan etene äärettömän nopeasti") and check-1 ("lähes heti") say the change spreads at a finite speed. This is a fair simplification (C), so it does not block. Fix: write "lähes yhtä aikaa".
- lessons/FY6/fy6-1/sim-spec.md:1 — "kaikki lähtevät liikkeelle yhtä aikaa" has the same wording. Fix: write "lähes yhtä aikaa", so the spec matches the theory.
- inquiry.json simulaatio `calc` — "Lampun kirkkaus kasvaa lampun tehon mukana" uses teho before this course defines it. It is known from FY2, so it can stay. Optionally write "lampun tehon (sekunnissa saaman energian) mukana".

## Checked
- I recomputed every number in lesson-answers.py with my own formulas in one script, and all of them match: the worked example (180 C, 1,1·10^21 electrons), exp-1 0,200 A and its mistakes 20 and 5, exp-2 0,100 A, the transfer task 432 kJ (mistakes 7,2 and 12 000, 0,12 kWh, the estimate 450 kJ), check-2 5400 C (90, 1350, 1,5 Ah) and the exit ticket 6,0 J.
- Simulation: I = U/(n·15 Ω) gives Q = 1,00/2,00/3,00 C with one lamp and half that with two. My own run of the formula in `counts()` gives exactly I·10 s/0,05 C dots at both A and B for every phase. The model box states honestly that Q_A = Q_B is a property of the model. It also states the constant-resistance lamp, the ignored internal resistance and the magnified drift speed. One dot = 0,05 C ≈ 3,1·10^17 electrons is right.
- In the sim, the conventional current is clockwise from + (the top of the cells) and the electrons move the other way. A sits before the lamps and B after them. The open switch makes I = 0. Changing a setting clears the measurement.
- exp-1 and exp-2 each lock everything except the parameter they vary. simState gives QA and QB once the 10-s measurement has finished.
- pred-1 and pred-2, exp-2 question, kertaus, virhe, check-1, check-3: each has exactly one correct option. Every distractor's feedback names the actual misconception, and the model values in the feedback are right. pred-2 also holds for real lamps, because its wording says the current gets smaller without giving a number.
- Figures: in virhe-kaavio both lamp leads reach the + node and − is left open. valinta-a is correct, valinta-b has resistor symbols and valinta-c has the switch on a dead-end branch, which matches each figure's feedback. The symbol chart and the kaavio figure use the long thin line for + and show the current direction consistently with the photo figure.
- Definitions: I = Q/t, Q = Ne, U = E/Q, 1 A = 1 C/s, 1 V = 1 J/C. The 1,5 J per coulomb claim states its condition (no internal or wire resistance). The current direction is conventional + → − with the electron flow named separately. The text follows the guardrail on energy into heat (sisäenergia, siirtyy lämpönä).
- Magnitudes: drift speed under 1 mm/s (≈4·10^-5 m/s for 0,25 A) and the typical values in the table are realistic.
- Scope: within FY6 contents (voltage and current in DC circuits, circuit diagrams). Coulomb's law appears only as qualitative attraction and repulsion.
- Worked example and numeric solutions: each solves for the unknown in symbols first and has the seven stages. The significant-figure reasons are correct.
