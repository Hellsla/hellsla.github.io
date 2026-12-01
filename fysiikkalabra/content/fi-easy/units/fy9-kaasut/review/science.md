VERDICT: PASS
CONTENT-HASH: 141a457459acc553

## Blocking

None.

## Polish

1. inquiry `pallo`, Vastaus: the new reason for two significant figures does not hold up. "Tulos riippuu ratkaisevasti … $1/T_1 - 1/T_2$" and "$10\,{}^\circ\text{C}$ … kahdella merkitsevällä numerolla": an uncertainty of $\pm 0{,}5\,\text{K}$ in $T_1$ changes $\Delta m$ by only about $0{,}7\,\%$ (about $1{,}5\,\%/\text{K}$). Two figures really come from $V = 2800\,\text{m}^3$ (and $p = 100\,\text{kPa}$), as the version passed before said. The fi text is the same. The answer and tolerance are right.
2. inquiry `lt-6`, correct option feedback: "$W = Q_1 - Q_2 < Q_1$" still uses $W$, but the theory's derivation now writes the engine's work as $W_\text{k} = Q_1 - Q_2$. The text does explain that MAFY writes the engine's work as $W$, so this is not wrong. Writing $W_\text{k}$ here would match the derivation. The fi text is the same.

## Checked

- Diff since 0ad61480ae1b2f96. The new $W_\text{k}$ notation is right: $W = -W_\text{k}$, $\Delta U = Q - W_\text{k}$, a compression gives $W_\text{k} < 0$, the derivation gives $0 = (Q_1 - Q_2) - W_\text{k}$, and the kone figure and its aria-label give $W_\text{k} = 350\,\text{J} = 1000\,\text{J} - 650\,\text{J}$. This agrees with the kartta figure (MAFY $\Delta U = Q + W$, $\eta = W/Q_1$), `manta`, `tyo`, s9 a/d (solutions $\Delta U = Q - W_\text{k}$; $Q + W_\text{k}$ appears only as a stated mistake) and s7 d. The units now written in LaTeX are right.
- New prediction `ennuste-mittari`: exactly one correct option (185 kPa). My recomputation: total $331 \cdot 253{,}15/293{,}15 = 285{,}8\,\text{kPa}$, gauge $184{,}8\,\text{kPa}$ (−19,6 %), kelvin ratio −13,6 %, wrong option $230 \cdot 0{,}864 = 199\,\text{kPa}$. Each feedback has the right mechanism (slower particles hit the walls less often and more weakly; the gauge shows only overpressure). Correct flags, numbers and reveal are the same as fi.
- One script recomputed every number answer: aineisto 0,0602 mol, luukku 17,66 kN, pumppu 151,5 kPa, pallo 832,3 kg (and the 87 942 and 28 701 mistakes), manta 750 J, tarkistus-2 58,33 kW, kaivo 10,3 m, celsius 114 kPa, tyo 750 J. Tasks s1–s9: 562,1 / 21,19 / 650,0 kPa; 34,92 kg / 174,6 kW / 84,0 %; −279,1 °C / 1,647 mmol (fit slope 0,1351 ml/°C; d gives a shift of about −11 K); 6,0 %; 25,45 g/mol; 11,21 / 18,69 kPa (wet: safety factor 1,6 < 2); 37,21 % / 2700 MW / 64,8 GWh / 11,31 K; 60 % / −273,15 °C / 63,3 kPa; 1850 J / 0,1026 mol / 1172,6 K. Every one is inside its tolerance.
- Compared with fi by script: the tasks' points, answers, tolerances, criteria keys and points (each part adds up: 15/15/20/15/15/15/15/11/14), the inquiry's correct options, numeric answers, tolerances, mistake values and reveal. All are identical.
- Ylipaine vs. kokonaispaine, kelvin conditions, ideal-gas validity, the extrapolation as a model prediction, and the second-law statements: no guardrail breaks. "lämmöksi" appears only in a described mistake and as "luovutetuksi lämmöksi".
- The hash is the same at the start and the end.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 4 · Assessment 5
