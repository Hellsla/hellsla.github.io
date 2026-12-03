VERDICT: PASS
CONTENT-HASH: d15ab4b683dca6af

(Audit, full, round 1, fi-easy, also judged against NOTES.md §12. Unit hash from the packet; `practice.py hash fy9-sailymislait` printed e3b0c44298fc1c14, the hash of empty input, so I did not use it.)

## Blocking
- none

## Findings
No Critical. No Major. Every number I recomputed in the tasks, solutions, rubrics and inquiry feedback is correct. Part points add up to the stated 15, 15, 20, 15, 15, 15, 15, 14 (124).

- [Minor] unit.md, "Milloin käytät mitäkin lakia" list: "Kysytäänkö voimaa, ja tunnetaanko aika? Käytä impulssiperiaatetta." Tasks s6 c and s8 d ask for a force with the distance known (s1 b and s2 c are similar). The list then points a student to the wrong law, and only the hints repair it. Fix: add "Kysytäänkö voimaa, ja tunnetaanko matka? Käytä energiaperiaatetta ($W = Fs$)."
- [Minor] unit.md johda boxes (hydro and wind): "Hyötysuhde on $\eta = \tfrac{P_\text{a}}{P_\text{o}}$". $P_\text{a}$ is never named; only $P_\text{o}$ is ("tuo voimalaan tehon"). Fix: "$P_\text{a}$ on voimalan antama sähköteho."
- [Minor] unit.json key_concepts "liikemäärä": "$p = mv$. Liikemäärällä on suunta." The text says it has a direction, but the symbols are plain, while the formula section uses $\overline{p} = m\overline{v}$. Fix: use the overline form.
- [Minor] unit.md "Yleisiä virheitä": "$\Delta p = -mv - mv = -2mv$" does not say that the direction towards the wall is positive. Fix: add "Kun suunta seinää kohti on positiivinen,".
- [Minor] tasks.json s5 title "Katoaako liikemäärä?": the title names the quantity the task is about, so the heading narrows the model choice. The brief says no heading names the model. Fix: "Kärryjen törmäyskoe".
- [Minor] tasks.json s4 text: "ne eivät vielä käy nimellisteholla" already gives the condition that s4 a's rubric rewards under `assumptions` (1 p). The term "nimellisteho" is not explained in the task text. Fix: give the point for naming the assumption, not for the term, or drop the sentence from the text.
- [Minor] tasks.json s4 c (kind "word", 5 p): the claim can be judged from $h'/h = 4/3$ alone. The required 9,5 MW (2 p) is a side calculation, so the part tests less than it asks. Fix: "Laske sähköteho nyt ja padon korotuksen jälkeen" or give those points to the ratio.
- [Minor] tasks.json s6 d / solutions: all of the 40 % comes from the collision energy $E_\text{h}$. The ground's work, about $16\,\text{kJ}$ per blow, is larger and also becomes internal energy. The solution does not say so, which can confuse a strong student. Fix: one sentence in the assumptions criterion.
- [Minor] tasks.json s1 c criterion `reasonableness`: "Se tuntuu selvänä mutta turvallisena tönäisynä." The safety claim is not supported by anything in the task. Fix: use "Voima on suunnilleen laskijan paino, joten järkevä."
- [Minor] fi-easy wording: "valoportit", "ilmatyynirata", "vierimisvastus", "ominaislämpökapasiteetti", "ekstrapoloida" (s5 c criterion) are used without a first-time gloss. The task texts of s3 explain "ekstrapolointi", and the others do not. Fix: short "eli ..." glosses.
- [Minor] inquiry.json virhe-kimpoaminen, third option "Nopeudet piti laskea yhteen ilman massaa": it is too weak a distractor and no student would choose it. Fix: "Etumerkkiä ei tarvita, koska liikemäärän muutos on aina positiivinen."
- Not verified: the coverage file `docs/coverage/FY9.md` is not in the packet, so I cannot say whether its gaps are real. The tolerance semantics (absolute or relative) in s7 and s8 are not stated in the packet. The captures and the rest of the s7 and s8 solutions were skimmed, not read in full.

## Checked
- Level and variety: eight tasks. Energy and friction (s1, s2, s7), the graph with linearisation (s3), judging claims (s4), error analysis and experimental design (s5), combined modules (s6), force–time graph (s8). Source material to interpret (tables, graphs, bar chart), several connected parts of rising demand, and no formula named in a task text. Titles other than s5 do not name the model.
- Rubrics: criteria are observable, tied to shared keys, and no points go to irrelevant things. Mistake values (e.g. 58,34, 1,39, 65,0 in `aineisto`; 20,99, 26,45 in `pyoraily`) reproduce as real slips. Worked solutions follow the seven-step order, symbols before numbers.
- Inquiry: six diagnostic predictions with misconception-based distractors and feedback after commitment; the `aineisto` task refutes "liike-energia säilyy" with data. Workload (75 min) matches teacher.md (5+10+10+10+20+10+10).

## Scores
conceptual clarity 4 · pedagogical effectiveness 4 · exercise quality and variety 5 · YO readiness 5 · experimental reasoning and data analysis 5
(dimension 10, phone use of tasks: not scored, no captures opened)
