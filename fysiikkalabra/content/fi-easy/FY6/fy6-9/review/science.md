VERDICT: PASS
CONTENT-HASH: 31f4e3e3dd1770d8

## Blocking

## Polish
- inquiry.json ennuste-2, correct option feedback — It says "ja varaustaso laskee", but koe-2 locks $t = 0$, so the student never sees the charge level fall in that experiment. Only the negative current shows the discharge. — Keep the current alone as the evidence, or point the student to moving $t$ in the free simulation.
- inquiry.json simulaatio.howto — "Oranssi hehku näyttää, kuinka paljon sähköenergiaa muuttuu … sisäenergiaksi": the glow follows the power $R_\text{s}I^2$ (sim.js `Ps`), not an amount of energy. — Write "kuinka nopeasti (teho)".
- inquiry.json simulaatio.model — It says a charger under $3{,}40\,\text{V}$ empties the cell completely, but not that the model then stops the discharge at $0\,\%$ (the protection in sim.js `cell()`). — Add one clause saying so.
- lesson.md Kaava — The formula-sheet name "sähkökentän tekemä työ" for the battery's stored energy $W = UQ$ fits loosely. The text below defines $W$ correctly, so it is not wrong. — Change it only if a better registry name exists.

## Checked
- One script with my own model ($E$ linear in $q$, $U_\text{lat}-E$ decaying as $e^{-kt/(R+R_\text{s})}$). Koe 1: $2{,}2$ / $1{,}475$ / $0{,}989$ / $0{,}663\,\text{A}$, $E$ up to $4{,}169\,\text{V}$, levels $45$ / $76$ / $96\,\%$. Koe 2: $-0{,}88$ / $-0{,}08$ / $0{,}32$ / $1{,}12\,\text{A}$. Koe 3: $t_\text{full}$ $2{,}01$ / $1{,}37$ / $0{,}87\,\text{h}$, $W_\text{lat}$ $8{,}8$ / $9{,}2$ / $10\,\text{Wh}$, $\eta$ $86$ / $83$ / $76\,\%$, $7{,}6\,\text{Wh}$ stored each time. All agree with the text, the feedback and the conclusion's model answer.
- Energy flow: $9{,}0 = 7{,}6 + 1{,}12 + 0{,}28\,\text{Wh}$, $\eta = 84\,\%$. Measured in the image, the arrow widths are 237, 208 and 201 px, so the figure is to scale as it claims. The potential graph ($4{,}5$ / $3{,}62$ / $3{,}40\,\text{V}$) and the capacity graph ($0{,}50\,\text{A}$ for $4\,\text{h}$) are to scale too.
- Worked example: $2{,}0\,\text{A}$ and $3{,}90\,\text{V}$, solved symbolically first and checked from the charger's side. Without $E$ the current would be $16{,}8\,\text{A}$.
- Etsi virhe: $35$ / $4{,}0\,\text{A}$, and about $14\,\%$ without $R_\text{s}$ (the text's "noin $15\,\%$" is fine). Siirto: $1{,}68$, with the mistakes $2{,}5$ / $2{,}40$ / $1{,}75$. Tarkistus-2: $6{,}0$ / $48$ / $7{,}2\,\text{A}$ and $12{,}9\,\text{V}$.
- Phone $19{,}25\,\text{Wh}$, ratio $12 : 3{,}7 = 3{,}24$, power bank and laptop $37$ and $45{,}6\,\text{Wh}$, EV cell $222\,\text{Wh}$, Kaava check $14\,\text{Wh}$, exit ticket $9000\,\text{C}$.
- Physics: the battery stays neutral, the current reverses inside it while charging, $U = E \pm R_\text{s}I$, it charges only when $U_\text{lat} > E$, and with no diode a lower $U_\text{lat}$ discharges it. The text states the Li-ion constant-current then constant-voltage charging as a limit of the model. The energy and efficiency wording follows the guardrails.
- Exactly one correct option in each choice item, and every distractor's feedback is correct.
- sim.js implements the lesson's model. simState gives I, E, soc, tFull, Wlat and eta at each experiment's initial values, and the locks isolate the varied parameter. The koe-2 and 1280 px captures agree with the computed values.
- Scope: within FY6 "akut ja akun latauspiiri". The exponential appears only in the code, not in the student text.
