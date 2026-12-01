VERDICT: FAIL
CONTENT-HASH: 2c1f58913733f14a

## Blocking
- content/fi/FY2/fy2-7/exercises/solutions.md:242 (L2-05 Selitys) — A, causality. The rewrite turned "häviö pienenee paljon vähemmän kuin syötetty energia, koska putket ovat kuumia …" into "… mutta syötetty energia pienenee noin 48 %, koska putket ovat kuumia ja maa kylmää …". The reason now follows the clause about the energy fed in, so it reads as if the energy fed in falls because the pipes are hot. The comparison it is meant to explain (the loss falls less) is no longer stated, and the sentence has two "mutta". — Fix: "Lämmön tarve pienenee keväällä: syötetty energia pienenee ($820 \to 430\,\text{MWh}$) noin $48\,\%$, mutta häviö ($75 \to 49\,\text{MWh}$) vain noin $35\,\%$. Häviö pienenee vähemmän, koska putket ovat kuumia ja maa kylmää myös keväällä, joten häviö on suurempi osuus pienemmästä energiasta."

## Polish

## Checked
- Hash 2c1f58913733f14a at the start and at the end. The diff touches exercises.json (L2-06, L2-10, L3-04), solutions.md (L2-05, L2-06, L3-04, L2-10) and an answers.py comment.
- Recomputed: (75−49)/75 = 34,7 % ≈ 35 %; (820−430)/820 = 47,6 % ≈ 48 %; 11 603 − 11 341 = 262 MW; 262 − 210 = 52 MW; 52/11 603 = 0,45 %; 262/11 341 = 2,3 %; E = 11,603 GWh ≈ 11,6; wind 5571/11 341 = 0,491; nuclear 2594/11 341 = 0,229. All of them agree.
- answers.py runs: L2-10 11,603 (box 11,6 GWh, tol 0,02); L2-06 0,0625 MW; L3-04 6,593 MWh (box 6,6). No answer, unit or tolerance changed.
- L2-06: the table 16 / 4,0 / 1,0 / 0,25 MW at 20 / 40 / 80 / 160 kV is exactly ∝ 1/U². Saying "idealisoidut mallin arvot" is honest and states the condition: the same line and the same transmitted power. 320 kV gives 0,0625 MW.
- L3-04: the new assumption (the loss stays at 9,0 % of the energy sent) is the one the computed 6,0/0,910 needs. The added caveat is correct physics: a real pipe's loss depends on its temperature and hardly at all on one house's demand.
- L2-10: the parts were relettered a–c consistently in the task, Kysytty, Kaava, Sijoitus and answers.py. No leftover "d)". The removed parts leave no claim behind in the solution.
