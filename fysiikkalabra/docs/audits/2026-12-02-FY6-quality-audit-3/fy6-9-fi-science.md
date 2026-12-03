VERDICT: PASS
CONTENT-HASH: 9b94a40210b9ca99

## Blocking

## Polish
- inquiry.json `ennuste-2` correct-option feedback — says "ja varaustaso laskee", but `koe-2` locks $t = 0$, so the student's table cannot show the state of charge falling (soc stays $80\,\%$). The physics is right but the student cannot see it in the experiment (Minor, consistency) — say "mallissa varaustaso alkaisi laskea" or point to the faint $(t, I)$ curve.
- assets/sims/fy6/fy6-9/sim.js `readout` — when the cell discharges (U_lat < E), the readout shows negative "Laturista $W_\text{lat}$" and "akkuun $W_\text{akku}$" and "Hyötysuhde $\eta = 0\,\%$". The model is right but these labels can mislead (Minor) — hide η, or show "–", when $W_\text{lat} \le 0$.
- lesson.md `## Kaava` `kaavat` line "sähkökentän tekemä työ :: W = U Q" — the MAFY name is used where the text means "akkuun varastoitunut energia". The two agree only because the field's work becomes stored energy (Minor). The sentence before it already says this, so the name can stay. If the MAFY list allows it, a note "eli akun energia" would help.

## Checked
- Every number in the lesson and inquiry was recomputed with my own model (exponential approach of $U_\text{lat}-E$). Koe 1: $2{,}2/1{,}475/0{,}989/0{,}663\,\text{A}$, $E$ $3{,}40/3{,}763/4{,}006/4{,}169\,\text{V}$, soc $0/45/76/96\,\%$. Koe 2: $-0{,}88/-0{,}08/0{,}32/1{,}12\,\text{A}$ at $E = 4{,}04\,\text{V}$. Koe 3: $t_\text{full}$ $2{,}01/1{,}37/0{,}87\,\text{h}$, $\eta$ $86/83/76\,\%$. These match the feedback, the model answers and lesson-answers.py.
- Worked example: $2{,}0\,\text{A}$ and $3{,}90\,\text{V}$ (checked from both sides); $16{,}8\,\text{A}$ when $E$ is left out. Etsi virhe: $4{,}0\,\text{A}$ (35 A wrong; leaving out $R_\text{s}$ changes it by $14\,\%$). Siirto: $1{,}68$, mistakes $2{,}5$, $2{,}40$ and $1{,}75$. Tarkistus 2: $6{,}0$, $48$ and $7{,}2$. Kertaus: $10\,\text{W}$. Exit ticket: $9000\,\text{C}$.
- Text numbers: $19{,}25\,\text{Wh}$, $3{,}24\times$, $222\,\text{Wh}$, $37/45{,}6\,\text{Wh}$, $14{,}4\,\text{Wh}$, loop $0{,}88 + 0{,}22 + 3{,}40 = 4{,}50\,\text{V}$, $U = 3{,}62\,\text{V}$.
- Figures said to be to scale: the capacity graph (77,5 px/h, 285 px/A) and the potential graph (40,7 px/V: 4,5, 3,62 and 3,40 V placed right) are correct. In the energy-flow picture the band widths are 230, 195, 30 and about 7 px, which matches 9,0, 7,6, 1,12 and 0,28 Wh.
- In both purku/lataus circuits the polarity (long plate +), the current direction inside the battery and the energy arrows are right. The latauspiiri figure has the right current arrows and the voltmeter across the terminals.
- sim.js `cell()` is the same as lesson-answers.py. Its clamps (full, empty) and discharge when $U_\text{lat} < E$ match the `model` box. simState gives I, E, soc and tFull for every experiment. Each experiment locks the right parameters and varies only one.
- Conditions are stated where they are used: $U_\text{lat} > E$; the diode remark; $W = UQ$ with the nominal voltage; the constant-voltage model versus real CC/CV control. Efficiency uses the guardrail wording, "lämmöksi" does not appear, and the text never says the battery stores charge.
- Every choice item has exactly one correct option (kertaus, ennuste 1–2, virhe, tarkistus 1). Each distractor's feedback says why it is wrong.
- Scope: all within FY6 akut ja latauspiiri. The exponential law appears in no student text.

## Scores
- Dimension 1 (physics and mathematical correctness): 5. The model is consistent, every recomputed number agrees, and the conditions are stated.
- Dimension 6, physics (models and data): 5. The experiments isolate their variables, the numbers are called model values, and the model's limits (linear E, no CC phase) are stated in the sim box and the conclusion.
- Findings: the three Polish items above are Minor. There are no A or B findings.
