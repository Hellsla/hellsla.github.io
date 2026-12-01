VERDICT: FAIL
CONTENT-HASH: 542912f806b1412c

## Blocking
- content/fi-easy/FY2/fy2-7/exercises/solutions.md:241 (L2-05) — A, causality. The sentence now reads "Syötetty energia pienenee (…) noin 48 %, koska putket ovat kuumia ja maa on kylmää myös keväällä." That gives the wrong cause: the energy fed in falls because the heat demand falls. The hot pipes and the cold ground explain why the loss falls less. The comparison itself (the loss falls less than the energy fed in) is no longer stated. — Fix: "Syötetty energia pienenee ($820 \to 430\,\text{MWh}$) noin $48\,\%$. Häviö pienenee ($75 \to 49\,\text{MWh}$) vain noin $35\,\%$. Häviö pienenee vähemmän, koska putket ovat kuumia ja maa on kylmää myös keväällä. Siksi häviö on suurempi osa pienemmästä energiasta."

## Polish

## Checked
- Hash 542912f806b1412c at the start and at the end. The diff touches exercises.json (L2-06, L2-10, L3-04), solutions.md (L2-05, L2-06, L3-04, L2-10) and an answers.py comment.
- Recomputed: 26/75 = 34,7 % ≈ 35 %; 390/820 = 47,6 % ≈ 48 %; ΔP = 262 MW; 262 − 210 = 52 MW = 0,45 % of the consumption; 262/11 341 = 2,3 %; E = 11,6 GWh; wind 0,491; nuclear 0,229. All of them agree.
- answers.py: L2-10 11,603 (box 11,6 GWh), L2-06 0,0625 MW, L3-04 6,593 MWh (box 6,6). No answer, unit or tolerance changed.
- L2-06: the table is exactly ∝ 1/U². "Idealisoidut mallin arvot" is honest and correct.
- L3-04: the assumption that the loss stays at 9,0 % of the energy sent is stated in the task and matches 6,0/0,910. The caveat about a real pipe's loss is correct.
- L2-10: the parts were relettered a–c consistently. No leftover "d)". The removed parts leave no claim behind.
