VERDICT: FAIL
CONTENT-HASH: 63ec171fbf1ed180

## Blocking
- **B, s4 b model answer (paragraph 3):** "Kun ikkunat ovat kiinni, radonia hajoaa yhtä paljon kuin sitä tulee sisään." This holds only with no air exchange at all, and the next sentence says the air still changes. Radon's mean life is about 5,5 d, while air changes in hours, so ventilation removes nearly all of it and decay very little. The sentence names the wrong removal mechanism and contradicts the rubric ("Radonia kuitenkin poistuu vähemmän"). Suggested fix: "Sisään tuleva radon poistuu lähes kokonaan ilmanvaihdon mukana, koska hajoaminen on hidasta. Kun ilma vaihtuu vähemmän, pitoisuus kasvaa, kunnes poistuva määrä taas vastaa sisään tulevaa."

## Polish
- s4 b rubric conclusion: "ikkunat ja ilmanvaihto suljetaan", but the claim in the task closes only the windows.
- teacher.md Arviointi: "Kaikki aineistot ovat keksittyjä" is not true for s7, which uses real Yle and LLNL data.
- s6 b: "massaa muuttuu energiaksi" is level C. The unit.md wording (the mass decreases and the matching energy is released) would be more consistent. The criteria disagree: units_precision says 1,51 kg, calculation says ≈ 1,5 kg.

## Checked
- One script recomputes every answer and solution number with my own formulas: s1–s9, the inquiry numerics and their mistake values, the photon energies of the hook and figure, and the s3 least-squares fit. The fit gives k = 4,127e-15 V s, intercept −2,243 V and f0 = 5,435e14 Hz; the read-off h = 6,608e-34 J s; the largest residual is 0,015 V. For s5, the ln-fit gives 153,1 s, the raw fit 157 s, the two-point value 151 s and the group's reading 166 s. All agree. The claimed 6 % Al attenuation at 662 keV is right (5,9 %).
- The points add up: 20 + 6·15 + 2·13 = 136.
- Figures: vaimennus = 80·0,5^(d/5,0); hubble-t passes through (250; 18 000). Log-axis and halving-curve coordinates right.
- Every choice item has exactly one correct option, and the feedback is right. The 1s 90 % radius is about 0,14 nm.
- The s7 Yle article was fetched: 3,15 and 2,05 MJ, the pot comparison, the 13.12 correction, LLNL and helium all match the rubric.
- Scope is FY8 with FY1–FY6 links. Conditions are stated (v = cz for small z, constant expansion rate, constant dose rate, full power). Safe-side rounding: s8 d gives 24 cm.
