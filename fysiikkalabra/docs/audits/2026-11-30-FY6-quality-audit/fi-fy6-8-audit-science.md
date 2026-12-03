VERDICT: PASS
CONTENT-HASH: 9f4f47390e92288f

## Blocking

## Polish
- inquiry.json:siirto solution, Järkevyys — Minor (B). "Ajovalon teho on verrannollinen jännitteen neliöön, kun sen resistanssi pysyy likimain samana … ≈ 0,69-kertaiseksi". The condition is stated, but in *Resistanssi ja Ohmin laki* a filament's resistance falls with its voltage, so the power falls less than U². — Fix: add "todellisuudessa hehkulangan resistanssi pienenee hieman, joten teho laskee vähän vähemmän".
- lesson.md:Oikosulku, pysähdy answer — Minor. "Lähdejännite kuluu sisäiseen resistanssiin." "Kuluu" echoes the use-up misconception that the lesson's Yleinen virhekäsitys repairs. — Fix: "Koko lähdejännite jää sisäisen resistanssin jännitteeksi $R_\text{s} I$."
- inquiry.json:koe-1 question solution, Vastaus — Minor. "kaksi merkitsevää numeroa kuten jännitteiden erotuksessa $0{,}19\,\text{V}$". The same solution's readings give 0,191 V (three figures), so the stated reason does not match the data. — Fix: give the reason as the model readings' 3-decimal rounding, or state the answer as 0,201 Ω ≈ 0,20 Ω because ΔU is known to about ±0,001 V of 0,19 V.
- Slot scope — Minor. The slot's goal "akut ja akun latauspiiri" is only touched here (the car battery as a source); the charging circuit (U = E + R_s I) does not appear. Other FY6 chapters mention charging, so this is probably delegated. — Fix: confirm that the charging chapter covers it, or add one sentence that links forward to it.

## Checked
- Recomputed in one script: koe 1 (R = 1, 2, 4, 8 Ω) currents and terminal voltages, R_s from rows 1 and 4 = 0,2006 Ω, E = 1,60 V. The mistakes 1,0 Ω (U : I) and 1,2 Ω (E : I) are reproduced.
- koe 2: one cell 1,333 V, parallel 1,455 V, series 2,286 V. Prediction 2 has exactly one correct option, and every distractor's feedback is right.
- Worked example: I = 0,3625 A, R_s = 0,359 Ω, I_k = 4,41 A, solved symbolically first; rounding reason (ΔU = 0,13 V) right.
- Virhe: 0,667 A, 8,0 V, 1,0 V lost. siirto: 10,44 V, mistakes 2,16, 14,76 and 12,6 V, I_k = 1050 A, 180 A is 17 % of it.
- tarkistus-2 points (figures.py): least-squares slope −2,00 V/A and intercept 9,00 V; the drawn line (0; 9,0)–(1,5; 6,0) matches. Answer 2,0 Ω; mistakes 4,0 and 6,0 Ω.
- ui-graph to scale: E = 1,50 V, I_k = 5,0 A, triangle from 1 to 3 A gives 1,2 to 0,6 V.
- Model and potential figures: plate polarity, current + → − outside and − → + inside, drop R_s I below E.
- Series and parallel formulas, the reversed-cell rule, the 2 × AA numbers (3,20 V, 0,40 Ω; 1,60 V, 0,10 Ω), and the short-circuit numbers (8,0 A; over 1000 A).
- sim.js implements I = E/(R + R_s) and U = E − R_s I. The groups are 2E, 2R_s and E, R_s/2. The per-cell glow is R_s I_cell². The experiments' locks isolate R or the connection, and simState gives I and U. The sliders reach 1, 2, 4, 8 Ω.
- Model assumptions (constant E and R_s, ideal meters) stated in the theory, the sim box and the conclusion; extrapolation to I_k flagged as an assumption.

## Scores
- Dimension 1 (physics accuracy): 5. Every number recomputed agrees, and the model and its limits are stated where they are used.
- Dimension 6, physics consistency: 4. The theory, inquiry, sim and exit ticket agree. The one cross-chapter tension is the lamp power estimate.
- Findings: Critical 0, Major 0, Minor 4.
