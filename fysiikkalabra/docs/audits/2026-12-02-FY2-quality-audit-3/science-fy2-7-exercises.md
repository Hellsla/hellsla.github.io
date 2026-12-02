VERDICT: FAIL
CONTENT-HASH: a087415b76d715f9

Science audit of the exercise set of fy2-7 (full; quality audit, not a gate review). The hash was the same at the start and at the end.

## Blocking
- **Major, B.** `exercises/exercises.json:398` (L3-04 b, c) and `exercises/solutions.md:290`.
  - Problem: b) and c) assume the network loss is a fixed 9,0 % of whatever is sent. On that basis the solution says the plant saves 6,0 MWh : 0,910 = 6,6 MWh, "koska … laitos säästää myös sen matkalla häviävän osan". c) asks the student to justify this.
  - Why it is wrong: in a district-heat network the pipe loss is set by the water–ground temperature difference and by the pipe length, not by the heat delivered. The lesson says exactly this, and so does this set's own L2-05 solution (`solutions.md:242`: "häviö pienenee … paljon vähemmän kuin syötetty energia, koska putket ovat kuumia"). One house using less heat leaves the network loss practically unchanged, so the plant saves about 6,0 MWh, not 6,6.
  - Fix: state the model in the task ("oletetaan, että verkon häviö on edelleen 9,0 % lähtevästä energiasta"). Then either rewrite c) to say that this is a simplification, or change b) to the saving of energy sent.

## Polish
- Minor: `solutions.md:363` (L2-10 a). The task asks "kuinka suuri osa kulutuksesta tuotiin". The solution gives 210 MW and "2,3 % tuotantoa suurempi" but never the asked share, 210/11 603 ≈ 1,8 %.
- Minor: `solutions.md:367`. 12 791 − 10 647 = 2144 MW, but the text says "nettovienti oli 2142 MW". Either give the difference or say that 2142 is the page's own reading.
- Minor, provenance: L2-10 quotes Fingrid readings of 16.11.2026 at 10.48 and at 01.00 as measured data. Sums: production by source 11 370 vs 11 341; gap 52 MW. These are self-consistent, but I could not check them against the source (real-time page, no archive). The author should confirm they were really read.
- Minor: L2-09 answer 12,5 while the solution says "≈ 13 MWh". This is accepted only because the tolerance is 5 %. Since the percentages read from the figure have one figure each, either say why two figures are given, or set the answer to 13.

## Checked
- I recomputed all 21 numeric answers in one script with my own formulas. Each agrees with answers.py and exercises.json: 480, 32,4, 96,0, 120, 60, 4,8, 72, 72 MJ; 150, 1500, 10,96→11, 1200, 9,62, 0,0625, 12,5, 11,6 GWh; 21,0, 13,0, 65,7→66, 6,59, 4,14.
- L2-05: the monthly shares 9,15 / 8,95 / 9,84 / 11,4 % match the solution.
- L2-06: the data follow P ∝ 1/U² exactly (4,0, 1,0, 0,25). L3-05: p/P is constant (0,083), so the data are consistent with I²R and with the hint "kaksinkertainen virta → nelinkertainen häviö".
- L2-08: 40 vs 27 MWh; one correct answer and one correct reason.
- L1-06 and L2-07: exactly one correct option; the distractors' feedback is right (no energy disappears; the speed of the current does not matter).
- Percentages are taken from the energy sent throughout. Everything is solved in symbols before numbers, and the conversions are right (GWh/TWh→MWh, 1 kWh = 3,6 MJ).
- Sig-fig reasons name the really limiting data (4,0 %, 20 %, 2,4 kW, 20 MWh).
- Scope: no cmΔT, U-value or chained efficiencies.
- Sankey figure: 4 % and 9 % are readable and to scale. The answers are not shown.

## Scores
- Dimension 1 (physics accuracy): 4/5. The numbers are all right, but the L3-04 model with a fixed share of loss is presented as a mechanism the student must justify.
- Dimension 6 (consistency, physics): 3/5. L3-04 contradicts L2-05's explanation and the lesson's account of district-heat loss.
