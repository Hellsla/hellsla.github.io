VERDICT: PASS
CONTENT-HASH: da86523c46c3ef3e
MODE: audit (exercises), round 1. No Critical, no Major finding.

## Blocking
(none)

## Findings (Critical 0 · Major 0 · Minor 6)
- [Minor] exercises.json `fy2-5-L3-02` — "Ruokaa 2,4 kg, energiasisältö 18 MJ/kg, 12 MJ päivässä → 3,6 päivää" is a two-step plug-in with a "perustele laskusi" tail; it is level 2 work — add a reasoning twist (the hiker also needs more food because only part of the body's energy intake is used) or move to level 2.
- [Minor] exercises.json `fy2-5-L3-04` and `fy2-5-L3-05` — both compare pellet boiler (17 MJ/kg, 85 %) and light fuel oil (40,6 MJ/kg, 90 %) for house heating with four parts each and an efficiency drop; the second repeats the first's idea — make L3-05 a different context (e.g. a power plant's fuel per year, using the L3-03 style) or drop the pellet/oil pair from one.
- [Minor] exercises.json `fy2-5-L3-03` text "Muista: $1\,\text{W} = 1\,\text{J/s}$ ja yksi tunti on $3600\,\text{s}$" — the plan of the solution is handed over in a level-3 task — remove the reminder (the Teho chapter is a prerequisite).
- [Minor] exercises.json — the lesson's second idea (food label vs heat of combustion) is practised only as a conversion (`L1-05`, `L2-01`); no task asks the student to judge which quantity a number is — add a short concept choice at level 1 or 2.
- [Minor] exercises.json `fy2-5-L2-05` table at $0\,\%$ moisture $19{,}0\,\text{MJ/kg}$ vs lesson text "kuivan puun lämpöarvo on $16{,}2\,\text{MJ/kg}$" (MAFY) — different dry-wood values in lesson and task — say in the caption that the table is an example set.
- [Minor] exercises.json `fy2-5-L3-05` tolerance $0{,}01$ (1 %) for the answer 940 kg against 938 kg unrounded — a student using the rounded masses of part a) (3400 − 2500 = 900) gets 4 % off; the text says to use unrounded values, so it is fair but strict — raise to 2 %.

## What works
Counts 9/9/5 (23) exceed the FY2 minimums; level 1 is one law with a variety of contexts (gasoline, gas read from a figure, coal, peat, nuts, solve for mass, kWh, a MAFY look-up); level 2 has two-step tasks with efficiency, a table of moisture, an error analysis (L2-06, tonnes), an ordering task with mixed units (L2-08) and a graph/measurement task (L2-07: my slope check, 0,065 kg/min → 18 kW, agrees); level 3 has multi-part modelling with data (L3-04, L3-05) and a power-plant task (L3-03). Real values check out (ethanol 26,7 MJ/kg MAFY, 100 km car 48 MJ useful). Solutions follow the seven steps; L3-05's check compares the efficiency ratio $0{,}85 : 0{,}75 = 1{,}13$ with the mass ratio.

## Checked
exercises.json (all 23 tasks: texts, data, answers, tolerances), solutions for L2-08, L3-05 and the pattern of the rest; figure `fy2-5/lampoarvot` use; captures not opened.

## Scores
exercise quality 4 · exam readiness 4 · experimental reasoning 4 · phone use of tasks 4 (not seen)
