VERDICT: PASS
CONTENT-HASH: 6c0232067e34a48a

## Blocking

## Polish
- lesson.md (Yleinen virhekäsitys): "alle noin $10\,\text{MeV}$" holds for electrons. Photonuclear $(\gamma,n)$ thresholds in heavy nuclei are about $7$–$8\,\text{MeV}$, so "muutaman MeV:n" would be safer. The named contexts (Co-60, röntgenkuvaus) keep this at level C.
- exit-ticket.json: "Lyijyn puoliintumispaksuus on gammasäteilylle $5{,}5\,\text{mm}$" is the value for the $662\,\text{keV}$ line only. Suggested wording: "cesium-137:n gammasäteilylle".
- inquiry.json ennuste-1 correct feedback: the alpha source gives $9$ pulses behind the aluminium. The model makes all of them background ($T = 0$), and the feedback could say so outright, so that no student reads $9$ as alpha getting through.

## Checked
- One script recomputed every number with my own formulas and printed them next to lesson-answers.py. They all agree: visible light $1{,}72$–$3{,}26\,\text{eV}$; $60\,\text{keV}/12{,}6\,\text{eV} = 4762$, rounded down to $4{,}7\cdot10^3$; $5{,}49\,\text{MeV}/34\,\text{eV} = 1{,}6\cdot10^5$ ion pairs, about $3{,}9\cdot10^3$ per mm; $4\,\text{MeV} \to 1{,}2\cdot10^5$; $(1/2)^3 = 0{,}125$; worked example $23{,}77 \to 24\,\text{mm}$; siirto $5{,}568\,\%$ with mistakes $84{,}7$, $94{,}4$ and $12{,}0$; exit ticket $0{,}25$; alpha-to-electron mass ratio $7295$.
- Half-value thickness table: from NIST XCOM $\mu/\rho$ at $662\,\text{keV}$ I get Pb $5{,}5$, Fe $12{,}0$, Al $34$, concrete $39$ and water $81\,\text{mm}$. Concrete/lead is $7{,}0$ ("noin seitsemän").
- Sim beta model: Katz–Penfold gives a range of $1{,}10\,\text{g/cm}^2$ and $\mu = 17E_\text{max}^{-1{,}14}$ gives $6{,}6\,\text{cm}^2/\text{g}$. Both are correct for $E_\text{max} = 2{,}28\,\text{MeV}$. $5\,\text{mm}$ of Al is $1{,}35\,\text{g/cm}^2$, past the range, so beta gives 0. Paper's $d_{1/2} \approx 100\,\text{mm}$ is plausible.
- I reproduced the sim's seeded counts with my own mulberry32: koe 1 is $5/550/577$, koe 2 is $9/4/535$ (tausta $3$), koe 3 is $590, 332, 175, 89, 57$. Net ratios are $0{,}56$ and $0{,}29$. Every number in the feedback, model answers and sim-spec matches.
- Experiments: each one varies only its own parameter. Koe 3 uses $n = d$ in mm (1 mm plates). `pulssit` is in simState. Changing a setting resets $k$, so the seeded first count holds. The last commit changed sim.js graphics only.
- Figures: the energia log-axis positions (visible light, $12{,}6\,\text{eV}$, $60$ and $662\,\text{keV}$) are correct. The vaimeneminen figure is to scale: the Pb points at $5{,}5/11/16{,}5\,\text{mm}$ sit at $0{,}5/0{,}25/0{,}125$; Al at $25\,\text{mm}$ is $0{,}60$ and Pb $0{,}043$. tuntematon starts at $800$, reaches $400$ at $12\,\text{mm}$, $200$ at $24$ and $50$ at $48$.
- Interaction table: the photoelectric/Compton crossovers (water $0{,}03$ and $25\,\text{MeV}$, lead $0{,}5$ and $5\,\text{MeV}$) and the $1{,}022\,\text{MeV}$ pair threshold are correct.
- Every prediction and check has exactly one correct option, and every distractor's feedback is right. The model answers match the theory.
- The model box states each simplification: no alpha energy loss in air, one radiation type per source, no bremsstrahlung, every hit counted, no dead time.
- The hash is the same at the start and the end.
