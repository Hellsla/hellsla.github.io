VERDICT: PASS
CONTENT-HASH: 72129cac0a084efb

Audit round 1, full, unit fy9-lampo (fi). Judged from the packet alone; unit hash unchanged at the end (72129cac0a084efb). `practice.py hash` printed an empty-input hash (e3b0c44298fc1c14), so the hash above is the unit hash.

## Blocking
(none)

## Findings

- [Major] sovella s8 "Jääpalan lämmitys" (tasks.json s8; inquiry.json `aineisto`) — duplicates the Tutki task. Same figure `fy3-7/melting-curve`, same $0{,}60\,\text{kg}$, $-16\,{}^\circ\text{C}$, $20\,\text{kJ}$, and the same $c = 2083$ calculation. The inquiry's model answer already gives $s \approx 333\,\text{kJ/kg}$ ("Samasta kuvaajasta sulamislämpö on $s = 200\,\text{kJ} : 0{,}60\,\text{kg} \approx 333\,\text{kJ/kg}$") and the water step ($4{,}2\,\text{kJ/(kg}\cdot\text{K)}$). So s8 a and b are not an unfamiliar situation, and c and d only add the water step. Fix: replace s8 with a new situation (other mass, other temperatures, e.g. a heating curve to be drawn from a table, or a mixture of ice and water to be solved for its end state, which the unit's main stumbling block, lt-5, calls for), or change the inquiry's Tutki to a different figure.

- [Major] coverage of the unit's content — no independent task practises $\Delta U = Q + W$, lämpölaajeneminen with $\alpha$, or a jään ja veden lopputilan päättely (does all the ice melt?). unit.md and teacher.md call the last "ylioppilaskokeen yleisin kompastus", yet the only tasks on it are inquiry lt-5 and the calorimeter s5, where the ice melts fully. Expansion appears only in the inquiry's `masto` and `kansi`, and s4a asks about water's density anomaly, not about $\alpha$. Fix: one of the weakest tasks (s8, or s7) becomes a mixture task with an unknown end state, or a task with expansion (e.g. a gap, a kutistusliitos, a bimetal) and an interpretation part.

- [Minor] s7 "Metallikappaleen lämmitys" — three routine parts (a slope, b $c = P\Delta t/m\Delta T$, c time) with level 1–2 demand, and hint 2 of b gives the equation. Part d is the only reasoning. Together with s8, two of the eight tasks have the same pattern (read a graph, compute $c$). Fix: make the data a table whose graph the student draws, or ask the student to detect from the curve the heat loss.

- [Minor] titles and prompts that name the quantity: s5 "Jään sulamislämpö kalorimetrillä", s3 "Kiehuvan veden höyrystyminen" and "Määritä veden ominaishöyrystymislämpö", s8 b "Määritä jään ominaissulamislämpö", s7 b "Määritä ... ominaislämpökapasiteetti"; tasks.json `intro` lists "lämpömäärän, olomuodon muutokset, lämpötasapainon, lämpölaajenemisen ...". NOTES.md §9 asks for no heading that names the model. Fix: neutral titles (e.g. "Jäähalli", "Kiehumiskoe", "Mukikoe") and "Määritä aineen ..." in the prompts; shorten the intro.

- [Minor] s6 d "moottorijarrutus" — hint 2 ("Kumpi kohde pystyy luovuttamaan sisäenergiansa ilmaan suurella teholla ... ylikuumenematta?") gives the whole three-point answer; for a 3-point task the reasoning is thin. Fix: a more open hint, or data (the heat capacities of the disc and the engine).

- [Minor] s8 text gives $c_\text{v} = 4{,}18\,\text{kJ/(kg}\cdot\text{K)}$ and calls it "MAFY-taulukon arvo", while the rest of the unit and unit.md use $4190\,\text{J/(kg}\cdot\text{K)}$. Fix: one value (P9 allows both, but the source note should be accurate).

- [Minor] workload (teacher.md): the 35–55 min slot holds four choices and four calculations, among them `juhlajaat` (three phases) and `katko` (two quantities): about 3 minutes per calculation. The 10 min for Tarkista with exit ticket, and the 5–15 min for six ennusta questions, are tight. Fix: suggest in teacher.md which of the four calculations are home tasks, or cut one of the six lähtötaso questions (lt-1 is easy and is only a recall of one rule).

- [Minor] inquiry `aineisto` text "Mallivastauksessa on myös sulamislämpö ja veden ominaislämpökapasiteetti samasta kuvaajasta" invites peeking (see the first Major). Also "lukematarkkuus" (solution, Kuvaajan lukeminen) should be "lukutarkkuus"; "kahden numeron tarkkuinen" in `amme` reads awkwardly (a "kahden merkitsevän numeron tarkkuinen").

- [Minor] s3 b criterion accepts "2,2–2,3 MJ/kg" but the answer tolerance $0{,}04$ accepts about $2{,}17$–$2{,}35$; the two ranges should agree.

## Verified, no defect
Recomputed the numbers of s1 ($21{,}88\,\text{GJ}$, $17{,}4\,\text{h}$, shares $82/16/2\,\%$), s2 ($81{,}6\,\text{K}$, $1{,}67\,\text{kW}$, $35{,}8\,\%$), s3 (least-squares slope $0{,}1326\,\text{g/W}$ gives $r \approx 2{,}26\,\text{MJ/kg}$, intercept about $69\,\text{W}$, single-run $2{,}54$), s5 ($370{,}8$ and $333{,}0\,\text{kJ/kg}$), s6 ($31{,}5$, $133{,}7\,\text{K}$, $40{,}2\,\%$), s8 ($270{,}2\,\text{kJ}$, $0{,}30\,\text{kg}$), `amme`, `juhlajaat`, `masto`, `katko`, `tarkistus-2` and the mistakes' values: all agree. Rubric points sum to each part's points. The planted misconceptions are authentic: the ice master (s1c), the ice fisher (s4c) and the group's report (s5, which asks for a conclusion drawn from the data). The inquiry's distractors are misconception-based and their feedback repairs them (lt-5 option 4, `kaide`, `jaalasi`).

## Checked
- Whole packet read: unit.md, inquiry.json, teacher.md, tasks.json, solutions.md (s1, s2, s4, s8 and the rest in outline), figure sources omitted by the packet. Captures and the browser not opened: the figures (`heating-line`, `melting-curve`) and the s3 graph are not judged here.
- docs/coverage/FY9.md is not in the packet and was not judged.

## Scores
conceptual clarity 4 · pedagogical effectiveness 4 · exercise quality and variety 3 · YO readiness 4 · experimental reasoning 4
