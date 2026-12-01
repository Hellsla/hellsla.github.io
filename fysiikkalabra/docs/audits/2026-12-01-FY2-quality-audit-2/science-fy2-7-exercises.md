VERDICT: FAIL
CONTENT-HASH: a087415b76d715f9

Audit (full), science reviewer, fy2-7 exercise set (exercises.json, solutions.md, answers.py). Every answer was recomputed by my own script (/tmp/claude-0/audit/fy27.py). All 20 numeric answers agree with answers.py and exercises.json, and each tolerance admits the correctly rounded answer.

## Blocking
- [Major, B] exercises.json:398 (fy2-7-L3-04 b, c) and solutions.md:290: "Laitoksen säästö on suurempi kuin talon säästö, koska … laitos säästää myös sen matkalla häviävän osan" (answer 6,0 MWh : 0,910 = 6,6 MWh).
  - **The problem:** the result holds only if the network's loss stays a fixed 9,0 % of the energy sent when one house's demand falls. The task does not state this assumption.
  - **Why it is wrong:** district-heating pipe loss is set by the pipe temperature and the length of the network. It hardly changes when one house uses less heat. The set's own L2-05 solution says exactly this (solutions.md:242: "häviö pienenee … paljon vähemmän kuin syötetty energia, koska putket ovat kuumia ja maa kylmää myös keväällä").
  - **The consequence:** part c asks the student to justify, as physics, a mechanism that the same set contradicts.
  - **Fix:** state the model in the task ("Oletetaan, että verkon häviö on $9{,}0\,\%$ lähtevästä energiasta myös parannuksen jälkeen"). In the model answer of part c, call the extra saving a result of this model and add that a real pipe's loss depends mainly on its temperature and hardly at all on one house's demand.

## Polish
- [Minor] solutions.md:367 (L2-10 c): "tuotanto 12 791 MW ja kulutus 10 647 MW, joten … nettovienti oli 2142 MW". The subtraction gives 2144 MW. Either give it as the page's own reading ("sivun mukaan 2142 MW") or write 2144 MW.
- [Minor] solutions.md:242 (L2-05): "häviö pienenee (75 → 49 MWh) paljon vähemmän kuin syötetty energia (820 → 430 MWh)". The loss falls by 35 % and the energy sent by 48 %, so "paljon" overstates the difference. Suggested fix: "suhteessa vähemmän".
- [Minor] exercises.json:184 (L2-06): "häviöteho mitataan eri jännitteillä". The data follow 1/U² exactly, which real measurements would not. The task is labelled *esimerkkiaineisto*, but "lasketaan mallilla" would avoid presenting ideal values as measured.
- [Minor] solutions.md (L1-09 Järkevyys): "20 · 4 = 80 MJ hieman pienennettynä" is not a real check. Use 20 · 3,6 ≈ 70 MJ, or the check 72 MJ : 3,6 = 20 kWh.

## Checked
- L1: 480 MWh; 32,4 MWh (9 % read from the Sankey figure); 96,0 %; 120 MW; 60 kWh; 4,8 %; 72 kW; 72 MJ (1 kWh = 3,6 MJ). All right.
- L2: 150 MWh (correct base: 750 MWh sent); 1500 MWh; 10,96 → 11 MW; 1200 kWh; 9,62 % (months 9,15 / 8,95 / 9,84 / 11,4 %); 0,0625 MW (loss ∝ 1/U²); 40 vs 27 MWh; 12,5 MWh; 11,6 GWh.
- L2-10: the 262 MW gap minus the 210 MW net import leaves 52 MW, 0,45 % of consumption. Wind is 49,1 % and nuclear 22,9 % of production. Fingrid is named with the reading time. OL3 at 1600 MW is right.
- L3: 21,0 MWh; 13,0 MWh; 1314 MWh / 20 MWh = 65,7 → 66 houses; 6000 / 3600 / 4500 kWh, so option A; 4,14 % (1016 MWh sent, 42,09 MWh lost).
- L3-05 data are internally consistent with loss ∝ I²: the loss share / power is 0,083 % per MW in every period. This matches the hint "kaksinkertainen virta → nelinkertainen häviö". 19–24 is 43 % of the day's loss.
- Every multiple-choice item (L1-06, L2-07, L2-08 with its reasons) has exactly one correct option, and each distractor's feedback is physically right.
- The significant-figure reasons name the datum that really limits each answer.
- Scope: no P = UI, no cmΔT, no chain product.
- The hash was the same at the start and the end.

## Scores
| Dimension | Score | Reason |
|---|---|---|
| 1 Physics and mathematical correctness | 3 | One unstated model condition (B) that the set itself contradicts; all numbers right |
| 4 Exercise quality (physics) | 4 | Varied, correct, data tasks with sound models; L3-04's mechanism needs its assumption |
| 6 Experimental reasoning (physics) | 4 | Data labelled as example or with a source; ideal "measured" table in L2-06 |
