VERDICT: PASS
CONTENT-HASH: bf9d8cb844f7a5a2

## Blocking
None.

## Polish
- inquiry.json `ennuste-1` and koe-2 (sim seed): behind $5\,\text{mm}$ of aluminium the alpha source's first count is $9$ while the background row of the same table is $3$ (the alpha's model transmission is $0$; Poisson mean $4$, $P(N \ge 9) \approx 2\,\%$). The feedback calls it background-level random variation, which is true, but a student reading the table may take 9 vs 3 as alpha passing aluminium. Consider a seed offset or one sentence in the koe-2 intro that only gamma is "selvästi" above background (hundreds of pulses).
- lesson.md "Puoliintumispaksuus riippuu aineesta ja energiasta": "monilla energia-alueilla … noin seitsemän kertaa paksumman" reads as general; the factor $39 : 5{,}5 \approx 7$ holds for $662\,\text{keV}$ (the table's energy). Could say "cesium-137:n säteilylle" in that sentence (C-level, not a finding of error).

## Checked
- Recomputed in one script (own formulas, plus a Node run of sim.js's mulberry32 count): ion pairs $60\,\text{keV}/12{,}6\,\text{eV} = 4762 \to 4{,}7\cdot10^3$ (down, "at most"); Am-241 $5{,}49\,\text{MeV}/34\,\text{eV} = 1{,}6\cdot10^5$, ~$4\cdot10^3$ per mm over $4{,}1\,\text{cm}$; $4{,}0\,\text{MeV}$: $1{,}2\cdot10^5$; pysähdy $0{,}125$; Esimerkki $23{,}77 \to 24\,\text{mm}$ and its 4/5 HVL check; siirto $5{,}57\,\%$ and mistakes $84{,}7$, $94{,}4$, $12{,}0$; tarkistus-2 $12\,\text{mm}$ (figure: $800 \to 400$ at 12, 200 at 24, 50 at 48); exit ticket $2{,}48\,\text{eV}$.
- Sim counts from sim.js (Node) = lesson-answers.py = all quoted values: koe-1 5/5/550/577, koe-2 3/9/4/535, koe-3 590/332/175/89/57; nets 586, 328, 171, ratio $0{,}29$. Experiments isolate the varied parameter (aine and n locked, or lahde and aine locked); `n` plates of $1\,\text{mm}$ lead = mm; `simState.pulssit` gives the measured key.
- Physics data: HVL at $662\,\text{keV}$ (Pb 5,5, Fe 12, Al 34, concrete 39, water 81 mm) vs XCOM; Pb at $60\,\text{keV}$ $0{,}12\,\text{mm}$; water $12{,}6\,\text{eV}$, $W = 34\,\text{eV}$; photoelectric/Compton/pair dominance ranges in water and lead; pair threshold $1{,}022\,\text{MeV}$; Sr-90/Y-90 beta $1{,}1\,\text{g/cm}^2 \approx 4\,\text{mm}$ Al, $\mu/\rho \approx 6{,}6\,\text{cm}^2/\text{g}$; Cherenkov caption; GM mechanism and equal pulses; alpha in tissue $\sim 0{,}04\,\text{mm}$.
- Figures: energy axis (50 px/decade: 12,6 eV, 60 keV, 662 keV placed right); attenuation graph to scale (Pb 1/2, 1/4, 1/8 at 5,5/11/16,5 mm; Al 0,60 at 25 mm).
- Every choice item has exactly one correct option; distractor feedback correct. Model limits (one radiation type per source, every photon counted, no dead time, alpha air loss ignored, narrow beam) are stated in "Mallin oletukset". Sterilisation/activation statements, radon, internal-alpha reasoning, scope (FY8 central content) fine.
