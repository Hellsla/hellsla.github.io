VERDICT: PASS
CONTENT-HASH: 72d14eb6f650520b

## Blocking
None.

## Polish
- k5 b (C, fair simplification): "absorboi vain fotoneja, joiden energia on täsmälleen sama kuin kahden energiatason erotus" leaves out ionisation, which part c uses (a photon above the ionisation energy is also absorbed). It does not change the answer, because visible photons ($1{,}8$–$3{,}1\,\text{eV}$) can do neither. The Finnish original says the same.
- k6 source note: the $1\,\text{mSv}$ limit is credited to säteilylaki 859/2018. From memory, not checked against the source: the number itself is set in the decree VNa 1034/2018. Chapter fy8-13 cites the act too, so any change belongs in both.

## Checked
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
