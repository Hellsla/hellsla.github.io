VERDICT: PASS
CONTENT-HASH: c948c7774cc80f1b

Full review (round 3): unit.md, unit.json, inquiry.json, teacher.md, Sovella set (tasks.json, solutions.md, answers.py, figures.py).

Blocking:
- none. The round 2 blocker is fixed: s2 "Hyväksytään myös" now names the swapped graph $(R, L)$, with slope $A/\rho$ and $\rho = A/k$. The teacher.md FY7 line is gone, and s3 a now speaks of net transfer.

Polish:
- s1 c and s3 c "Hyväksytään myös" still accept $214\,\text{W}$ and $1{,}45\,\text{W}$ when the precision is justified by the a-result or by $15{,}0\,\text{K}$. That rewards a wrong justification, because $18\,\text{N}$ and $0{,}50\,\text{kg}$ limit the answers to two figures. Better: accept one extra figure without the precision point.
- s3 c Vastaus: "kuten … ajassa $6{,}0\,\text{h}$". The task sets the time span ("kuuden tunnin kuluttua"), and by P7 such a span is exact. The mass alone gives the two figures.
- s1: $18\,\text{N}$ at $4{,}4\,\text{m/s}$ is about twice a road bike's typical resistance, and the Järkevyys line calls the air drag "pieni". This is plausible on a rough road, so it is not wrong.
- s2 d: the lead wires add to the intercept only if the voltmeter is connected outside the clips, and the setup does not say where it is.
- s4 a model: the water is heated "90 °C:een, ennen kuin se kiehuu", but the final temperature is read "kun keitin on sammunut". A kettle switches off by itself only at boiling, so the model should say that the group switches it off.

Checked: one script recomputed every number from the task data with my own formulas and printed both sets side by side. All agree, and answers.py agrees. Unit: the worked example (4,725 kWh, 3 s.f., check 2,4 h at 2 kW) and the time budget (310 + 50 min, 120 p). The Kuvaajat graph is to scale: the pixel points give an LSQ slope of 0,618, and the drawn line through (1,0; 1,02) and (5,0; 3,50) gives 0,62 m/s. Inquiry: the hook and Vastaukset (71,1 N; B 7,1 N would give 0,11 m/s²; A 1 p., B 4 p.); pred-1…6 (one correct option each, distractor feedback right, 5,0 MJ example); the 24 test tasks; every mistake value, each matching its feedback (e.g. −236,25 kPa, 357,7 kPa, 11,57 m/s, 58,75°, 91,2 nm, 364,7 nm); and check-1…3 (impulse model). Tolerances hold the rounded answers. The 12 choice and 12 numeric tasks match teacher.md. Sovella: s1 (36,2 kJ; 134 W; 214→210 W; 263→260 kJ; 12 %, about 8 climbs; 321 kJ at 18 %); s2 (LSQ 2,490 Ω/m, intercept 0,409 Ω; the read points lie on the line; ρ = 4,89·10⁻⁷ Ω·m, 2 % from 5,0·10⁻⁷; Cu 0,017–0,10 Ω; single point 8,93·10⁻⁷); s3 c (1,455 W; 52 W for an open mug); s4 b (86,2 %; 97 s; meter step 1,9 %). The rubrics add up to 15/16/14/16, and every criterion asks only what its task gives. The heat, net-transfer, melting and efficiency wording follows the guardrails. No data presented as measured is invented: every set is marked as an example.
