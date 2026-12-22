VERDICT: PASS
CONTENT-HASH: 9b70382a34609de6

## Blocking
None.

## Polish
- k6 d, Hyväksytään myös: $30\,\text{mm}$ is right only as a value computed from the student's own $\mu$; as a plate it gives $1.17\,\text{mSv}$. Optionally add "kun se seuraa omasta $\mu$:n arvosta". The key ($29.5$–$33.3$) also takes $29.5$–$29.9$; in whole millimetres the two agree.
- k5 b (C, fair simplification): "absorboi vain fotoneja, joiden energia on täsmälleen sama kuin kahden energiatason erotus" leaves out ionisation, which part c uses (a photon above the ionisation energy is also absorbed). It does not change the answer, because visible photons ($1{,}8$–$3{,}1\,\text{eV}$) can do neither. The Finnish original says the same.

## Checked
- Delta (B 538) from 85a6877ac84f8ac0; earlier checks stand. The k6 d "Hyväksytään myös" line now accepts $30\text{–}33\,\text{mm}$ only when it follows from the own $\mu$. That matches part c's accepted $\mu$ ($0.1137 \pm 5\,\%$ gives $29.9$–$33.1\,\text{mm}$, recomputed). The model answer (about $32\,\text{mm}$) is unchanged. The earlier k6 d polish item is resolved.
- **Delta (B 536) from 72d14eb6f650520b; earlier checks stand.** Recomputed from the table: $\mu = 0.1137\,\text{mm}^{-1}$, $d = 31.4\,\text{mm}$.
  - k6 d, $30$–$33\,\text{mm}$: this is the spread that part c's accepted $\mu$ ($0.1137 \pm 5\,\%$) gives, $29.9$–$33.1\,\text{mm}$. With the best-fit $\mu$ the yearly dose is $1.17\,\text{mSv}$ at $30\,\text{mm}$ (over the limit), $0.94$ at $32$ and $0.84$ at $33$.
  - k6 d equation detail: $(\dot{H}_0/9)e^{-\mu d}$ and the solved $d$ are right and match the solution.
  - k7 e: the task now asks for the assumption that the rubric scores (1 p).
  - k6 source note: the decree 1034/2018, 14 § (read on Finlex) sets $1\,\text{mSv}$ a year for the public and comparable workers.
  - Hash 85a6877ac84f8ac0 at start and end.
- Hash 72d14eb6f650520b at start and end.
- Previous findings are fixed: k6 d now has $e^{\mu d} = \tfrac{\dot{H}_0/9}{\dot{H}}$; the answer is rounded up to $32\,\text{mm}$ and agrees in solution d, solution e and both rubrics; k2 d Periaate states the condition "yhtä paljon" and agrees with the Mallivastaus.
- Dose recomputed: $1{,}05\,\text{mSv}$ a year at $31\,\text{mm}$, $0{,}94$ at $32\,\text{mm}$, $0{,}67$ at $35\,\text{mm}$.
- Numbers recomputed from the task data in an own script; all agree with the solutions and answers.py:
  - k1: $f_0 = 5{,}6 \cdot 10^{14}\,\text{Hz}$, ratio $5{,}4$, $2{,}74\,\text{V}$, $20\,\text{h}$, $5 \cdot 10^{7}$.
  - k2: $h = 6{,}81 \cdot 10^{-34}\,\text{J}\,\text{s}$, extreme lines $7{,}37$ and $6{,}18$, deviations from $hf/e$ $0{,}02$–$0{,}07\,\text{V}$ downwards.
  - k3: $3{,}18\,\text{min}$, $0{,}218\,\text{min}^{-1}$, $N(15) = 30{,}5$ (fit) or $31{,}0$ (read values), $3{,}5\,\%$.
  - k4: $28{,}30$ and $17{,}59\,\text{MeV}$, $3{,}37 \cdot 10^{14}\,\text{J/kg}$.
  - k5: $656{,}5$ and $121{,}6\,\text{nm}$, $2{,}80\,\text{eV}$.
  - k6: $0{,}1137\,\text{mm}^{-1}$, $6{,}10\,\text{mm}$, $31{,}4\,\text{mm}$, $3{,}9\,\%$.
  - k7: $0{,}321$, $1540\,\text{MBq}$, $511\,\text{keV}$, $2{,}43\,\text{pm}$, $5{,}32\,\text{mSv}$, $2{,}7\,\text{TBq}$.
- Each k1 item has exactly one correct option, and each explanation is right. Rubric points add up in every part.
- Correct options, answers, tolerances and points are identical to the fi and en versions (script).
- Model graphs k2, k3 and k6 viewed (raw SVG, labels not typeset): points, lines and marked readings are right. The k1 b graph was judged from figures.py only.
- Scope: no de Broglie wavelength, no Schrödinger equation; energy levels are given. Invented data is marked as invented.
