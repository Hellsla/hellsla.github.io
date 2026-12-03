VERDICT: PASS
CONTENT-HASH: bf95125481c53fd0

Science audit of the lesson fy2-7 *Energian siirtäminen: sähkö ja lämpö* (full, round 1; quality audit, not a gate review). The hash was the same at the start and at the end.

## Blocking
(none)

## Polish
- Minor, B: `inquiry.json:306` (tarkistus-1): "Kaksi kaukolämpöputkea siirtää saman lämpöenergian." The answer (the thinner insulation loses more) holds only if the two pipes are otherwise the same: length, water temperature and surroundings. Fix: add "muuten samanlaista" to the prompt.
- Minor, B: `inquiry.json:391` (tarkistus-3 model) and `lesson.md:86`: "jokaisessa muunnoksessa osa muuttuu lämmöksi" is also said of the lämpövarasto. A heat store does not convert energy from one form to another. It loses energy as heat through its insulation while the energy is stored. Fix: one clause saying that a heat store loses heat through its insulation.
- Minor: `lesson.md:81` (storage figure): the label of the stored energy form is "lämpö", while the text says "lämpöenergiaa". In FY2 "lämpöenergia" is allowed, but "lämpö" as a stored form goes against the guardrail "heat is energy in transfer". Fix: label it `\text{lämpöenergia}`.
- Minor: the wording of losses is mixed. Some places say "muuttuu sisäenergiaksi, joka siirtyy lämpönä" (lines 157 and 287, check-c2, exit ticket) and others say "muuttuu lämmöksi" (lines 86, 91 and 200, inquiry 205 and 274). FY2 allows both, but one wording would carry over to FY3 better.
- Minor: `lessons/FY2/fy2-7/lesson-answers.py:35-36`: `exit-1` (768 MWh) and `exit-3` (48 kWh) are left over. exit-ticket.json now holds only one written question.

## Checked
- I recomputed every number in one script. Worked example: 222,95 → 223 MWh and 22,05 → 22 MWh. Sig-fig reasons right.
- kl: 9,17 → 9,2 %. Mistakes: 10,1 (wrong divisor) and 3,3 (TWh, not %). sahko: 0,04 · 83 ≈ 3,3 TWh. 2,3× ratio right.
- Voltage table: one resistance R = 3,2 Ω with P = (P/U)²R gives 0,80, 0,026 and 0,0020 MW. The table is consistent with I²R, and the ×400 and ×20 feedbacks are right.
- Etsi virhe: 480/20 MWh. siirto: 15 % (mistakes 85 and 17,6). check 3: 500 MWh (mistakes 281 and 469). kertaus: 0,75.
- Exactly one correct option in every choice. Every distractor's feedback names the real error.
- Mechanism: a smaller current at a higher voltage gives less heating of the conductors (no I²R formula, as the scope requires). District-heat loss is explained by the temperature difference along the whole pipe. Energy conservation is stated.
- Sankey figure measured from the webp: the bands are 96/4 and 91/9 within about 1 px. It is to scale as its description says.
- Grid voltages 110–400 / 20 / 0,4 kV / 230 V are right. The figures' labels agree with the text.
- Scope: no work, cmΔT, U-value or chained efficiencies. Loss percentages are simple shares of the energy sent.
- Statistics (Energiateollisuus 2024: 83 TWh, about 4 %; district heat 36,0 / 32,7 TWh) are plausible and sourced. I could not check them online.

## Scores
- Dimension 1 (physics accuracy): 5/5. No errors. Only two unstated "otherwise the same" or heat-store conditions, both Minor.
- Dimension 6 (consistency, physics): 4/5. Theory, inquiry and exit ticket agree. The wording of the loss mechanism varies and one figure label says "lämpö".
