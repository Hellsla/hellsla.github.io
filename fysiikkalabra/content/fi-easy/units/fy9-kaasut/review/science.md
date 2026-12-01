VERDICT: PASS
CONTENT-HASH: 19e907d9a132dd24

## Blocking

None.

## Polish

1. inquiry `pallo`, Vastaus (carried over from the previous round, unchanged): the reason given for two significant figures does not hold up. "Tulos riippuu ratkaisevasti … $1/T_1 - 1/T_2$" and "$10\,{}^\circ\text{C}$ … kahdella merkitsevällä numerolla": $\pm 1\,\text{K}$ in $T_1$ changes $\Delta m$ by only about $1{,}5\,\%$. The two figures really come from $V = 2800\,\text{m}^3$ and $p = 100\,\text{kPa}$. The answer and the tolerance are right. The fi text says the same.

## Checked

- Full re-review of unit.md, unit.json, inquiry.json, teacher.md and the Sovella set (tasks.json, solutions.md, answers.py, figures.py). The diff since 141a457459acc553 is the `lt-6` feedback, which now uses $W_\text{k} = Q_1 - Q_2 < Q_1$. That matches the derivation and closes last round's polish item 2.
- I recomputed every answer in one script with my own formulas: s1 562,1 / 21,19 / 650,0 kPa (second lift 501 kPa, 0,42 m; $p\Delta V$ 25,0 kJ, outside air 3,81 kJ); s2 34,92 kg / 174,6 kW / 84,0 %; s3 −279,3 °C (the least-squares fit gives −279,1; the extreme lines −264,5 and −294,4, and a brute-force search of feasible slopes gives the same) / 1,646 mmol (one data point gives 1,680), d shift 11,1 K; s4 6,0 % (Carnot limit 8,3 %); s5 25,45 g/mol (200 kPa gives 26,7; 30 °C, counting the pumped air correctly, gives 26,6, and total pressure gives 17,2); s6 11,21 / 18,69 / wet 37,4 kPa (safety factors 1,6, 3,2 and 5,4); s7 37,21 %, 2700 MW, 64,8 GWh, 11,31 K (Carnot limit 49,7 %); s8 60 %, −273,15 °C, 63,3 kPa; s9 1850 J, 0,1026 mol, 1172,6 K. For a diatomic ideal gas, s9 gives $Q = 2625\,\text{J}$, which agrees with the given 2,60 kJ. Inquiry: aineisto 0,06017, luukku 17,66, pumppu 151,5, pallo 832,3 (mistake values 87 942, 3451, 28 701), manta 750, tarkistus-2 58,33, kaivo 10,3 m, celsius 113,6 kPa, tyre gauge 184,8 kPa. Each one is inside its tolerance, and every option's feedback numbers agree.
- Compared with fi by script: every part's points, answer, tolerance, kind and criteria keys, tags and points; the activity ids, correct options, option counts, reveals, numeric answers, tolerances and mistake values. All are identical. The parts add up to 15/15/20/15/15/15/15/11/14.
- Figures: the rengas bars are to scale (100 px per 100 kPa: 101, 230, 185, 331, 286). The s3 graph and extrapolation agree with the fit. The s6 force diagrams show the right forces: $F_\text{p}$ normal to the glass, the rim's $N$ equal to it, and static friction carrying the weight with $a$ upward. No velocity or acceleration is drawn as a force.
- Guardrails: ylipaine vs. kokonaispaine, the kelvin conditions, the stated thin-gas condition, extrapolation as a model prediction, heat pump lämpökerroin, the heat-engine limit not removed by removing friction, and the systematic error in s3 d. No "lämmöksi" appears except in a described mistake or as "luovutetuksi lämmöksi". Nothing is outside FY3/FY4 scope.
- The hash is the same at the start and the end.

## Scores

Definitions 5 · Models and conditions 5 · Causality 5 · Quantitative 5 · Simplifications 5 · Consistency 5 · Assessment 5
