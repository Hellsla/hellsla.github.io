VERDICT: FAIL
CONTENT-HASH: 0bf8fb665daab792

## Blocking
- content/fi/FY5/sovella/solutions.md, fy5-s3 "Hyväksytään myös", c-kohta — **B**: "poikkeaman voi selittää myös systemaattisella virheellä, kun … todetaan, että vakiosuuruinen lisäys ei muuta kulmakerrointa" holds only when the constant is added to the mass (or to T²). The most likely systematic error here is a constant timing error, and it does change the slope, because (T + δ)² = T² + 2Tδ + δ². Recomputed with 0,2 s added to every t₁₀: slope 1,98 → 2,04 s²/kg, k 19,9 → 19,3 N/m. As written, the text gives credit for a false statement. Fix: name the quantity, for example "systemaattisella virheellä massassa (esimerkiksi punnuksen koukun massa puuttuu) … massan vakiosuuruinen lisäys ei muuta kulmakerrointa"; if a timing error is also accepted, say that it changes the slope slightly. An older sentence that earlier rounds, mine included, missed.

## Polish
- tasks.json, fy5-s1 b — `value` 2580 kg is just over the limit of 2579 kg — use 2579.
- fy5-s3 d — the task asks for the added mass from the graph (14 g), the main solution uses m_j/3 = 15 g — say in Periaate that the two agree (0,434 and 0,433 m/s).
- solutions.md, fy5-s3 c — 0,02 s in T is 0,02–0,03 s² in T², near the intercept 0,028 s² — say that the conclusion rests on the observed scatter (at most 0,005 s²).
- tasks.json, fy5-s4 — the text gives 20,0 °C for the tuning, not for the recorded signal that b uses with 343 m/s — say that the signal was recorded at 20,0 °C.

## Checked
- The previous Blocking item (fy5-s3 d, "jousen potentiaalienergiaa") is corrected; rubric and solution now agree.
- s1 recomputed: 21,0 m; 2579 kg; 2,6 t gives 608 kNm; 412 and 608 kNm; 1916 kg; 3,06 t, rounded down; 0,598°; 0,157 m.
- s2: all five moons; slope 1,271·10¹⁷ m³/s²; M = 1,90·10²⁷ kg; r = 1,602·10⁸ m.
- s3: slope 1,982, intercept 0,0278 ± 0,004; k = 19,9 and static 20,0 N/m; 18,9 N/m through the origin.
- s4: 250 Hz; 0,686 m; 5,25 Hz; 94,0 dB; 1,0 h; 0,127 W.
- Figures drawn (labels as raw LaTeX): crane, force diagram (only G and S, a_n apart, net force towards the axis), both graphs and the signal match the data.
- Criteria points add up in all 18 parts. No ω or rotational dynamics.
- The hash was the same at the start and the end.
