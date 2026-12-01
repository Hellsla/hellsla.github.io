VERDICT: PASS
CONTENT-HASH: 2594c60d5ab9214c

## Blocking

## Polish
- inquiry.json:117 — The model box says that only a charger under $3{,}40\,\text{V}$ empties the cell completely. It does not say that the model then stops the discharge at $0\,\%$ (the cell's protection, as in sim-spec and `cell()`). — Add "ja suojaus pysäyttää purkautumisen, kun kenno on tyhjä".
- inquiry.json:320 — The feedback says that leaving out $R_\text{s}$ changes the result by "noin $15\,\%$". The real change is $4{,}57\,\text{A}$ against $4{,}0\,\text{A}$, about $14\,\%$. — Write "noin $14\,\%$", or keep it as a fair rough value.
- lesson.md:103 — The MAFY name "sähkökentän tekemä työ" for the battery's stored energy $W = UQ$ fits loosely. It stays correct because the text below names $W$ as energy and $U$ as the nominal voltage. — No change needed unless a better MAFY name exists.

## Checked
- I recomputed every number in one script with my own formulas and checked it against lesson-answers.py. For the model cell I integrated $\mathrm{d}q/\mathrm{d}t = (U_\text{lat}-E_0-kq)/(R+R_\text{s})$ numerically. Koe 1 gives $2{,}2$, $1{,}47$, $0{,}99$ and $0{,}66\,\text{A}$, with $E = 4{,}006$ and $4{,}169\,\text{V}$ and $96\,\%$. Koe 2 gives $-0{,}88$, $-0{,}08$, $0{,}32$ and $1{,}12\,\text{A}$. Koe 3 gives $t_\text{full}$ $2{,}01$, $1{,}37$ and $0{,}866\,\text{h}$, $W_\text{lat}$ $8{,}8$, $9{,}2$ and $10\,\text{Wh}$, and $\eta$ $86$, $83$ and $76\,\%$. All agree.
- Potential graph: $4{,}5 - 0{,}88 - 0{,}22 - 3{,}40 = 0$, terminal voltage $3{,}62\,\text{V}$. The vertical axis is to scale (about $40{,}7\,\text{px/V}$), and so is the capacity graph ($0{,}50\,\text{A}$ for $4\,\text{h}$ gives $2{,}0\,\text{Ah}$).
- Energy flow: $9{,}0 = 7{,}6 + 1{,}12 + 0{,}28\,\text{Wh}$, $\eta = 84\,\%$, where $W_\text{akku} = \int E\,\mathrm{d}Q$ and the mean $E$ is $3{,}80\,\text{V}$.
- Worked example: $2{,}0\,\text{A}$ and $3{,}90\,\text{V}$, checked from the charger's side too. Without $E$ the current would be $16{,}8\,\text{A}$, $8{,}4$ times too much. The voltage law is written symbolically first.
- Etsi virhe gives $35$ and $4{,}0\,\text{A}$. Siirto gives $1{,}68$, and its mistakes $2{,}5$, $2{,}40$ and $1{,}75$ each match the error they describe. Tarkistus-2 gives $6{,}0$, $48$, $7{,}2\,\text{A}$ and $12{,}9\,\text{V}$. Kertaus gives $10\,\text{W}$. The exit ticket gives $9000\,\text{C}$. The phone gives $19{,}3\,\text{Wh}$ and the ratio $3{,}24$. The cell gives about $220\,\text{Wh}$, and the power bank and laptop give $37$ and $45{,}6\,\text{Wh}$.
- Each prediction has exactly one correct option, and every distractor's feedback gives the right physics and the right model values. Hook: in the model, a cell at $10\,\%$ reaches $52\,\%$ in $0{,}5\,\text{h}$, which agrees with "noin puoleen".
- Each experiment's initial values and locks isolate its varied parameter. simState has I, E, soc, tFull, Wlat and eta. $t = 4{,}0\,\text{h}$ is longer than every $t_\text{full}$ in Koe 3.
- sim.js `cell()` is the same as lesson-answers.py. The full and empty stops, the reversed current arrows, the glow $\propto R_\text{s}I^2$ and the readout are right. The 1280 px capture shows $2{,}20\,\text{A}$ and $3{,}62\,\text{V}$. The model's limits are stated: linear $E$, no diode, a real charger works constant-current then constant-voltage, and the numbers are model values.
- Causality: the charging current falls because $U_\text{lat} - E$ falls. The battery stays neutral. Direction while charging: from + to − inside the battery, and $U = E + R_\text{s}I$. Energy becomes internal energy and moves to the surroundings as heat (guardrail wording).
- Scope (FY6, batteries and the charging circuit, no exponential function taught) and the glossary terms are consistent.
