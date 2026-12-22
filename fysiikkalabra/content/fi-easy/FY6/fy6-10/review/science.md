VERDICT: PASS
CONTENT-HASH: 2c42dfb495b62892

## Blocking

## Polish
- lesson.md:152 — "Eristeessä elektronit eivät pääse liikkumaan kappaleesta toiseen" can be read as saying that electrons cannot pass between insulators. That clashes with rubbing (wool to balloon, line 125). — Write "paikasta toiseen" or "kappaleen läpi". The fi version (line 54) has the same wording.
- lesson.md:147 — Grounding during induction: "johde jää varatuksi" holds only if the ground wire is removed before the rod is taken away. — Add "kun maadoitus poistetaan ennen kuin sauva viedään pois".
- lesson.md:101, inquiry.json hook question — "seinässä ei ole sähkövarausta": the wall does contain charges, and the theory then polarises them. — Write "seinä ei ole varautunut" or "seinän kokonaisvaraus on nolla".
- inquiry.json siirto solution, Järkevyys — The check does not decide anything, because the smaller charge and the shorter distance push F in opposite directions. — Give the scaling: (16/20)² · (6/5)² ≈ 0,92, so F ≈ 0,92 mN.
- inquiry.json johtopaatos `model` (carried from the previous report) — With two positive charges the field lines do not end on a charge. — Add "kun toinen varaus oli negatiivinen" before "Ne päättyivät negatiiviseen varaukseen".

## Checked
- Recomputed every number in one script with my own formulas: Q = ne examples, the pysähdy 0,10 N, the kuvaaja 4,0/1,0/0,44/0,25 mN, the worked example (0,24 mN, 24 mg, 0,96 mN), Etsi virhe (5,6·10⁻⁸, 5,6·10⁻⁴, 1,1·10⁻⁷ N), siirto 0,923 mN and its mistakes, tarkistus-2 30 nC (and 900, 3000), and the exit ticket (2; 1). All match lesson-answers.py and the text.
- The kuvaaja SVG is to scale (pixel positions match F(r) for 20 nC). check-graph: 9,0 mN at 3 cm and 1,0 mN at 9 cm, both on grid lines.
- Coulomb's law: its conditions are stated where it is used (point or spherically symmetric charges, vacuum with air nearly the same, redistribution on close conductors).
- Third law: text, figure, misconception section, ennuste-2 and the sim readout (F12 = F21) agree.
- Influence and polarisation: the actual mechanism is named (opposite charge nearer, force weakens with distance).
- ennuste-1/2/3, kertaus, virhe and tarkistus-1: exactly one correct option each. Every distractor's feedback is physically right.
- koe-1 and koe-2: the initial values are reachable on the slider steps, the locked parameters isolate the varied one, and simState has F, F12 and F21. koe-1's answer is 16.
- sim.js: force is k|q1q2|/r² in mN. Repulsion points outward and attraction inward. Arrows are 30 px/mN, with a cut mark when too long. Field-line heads point along E for either sign. The model box states that there is no induction and that the numbers are model values.
- Scope: the point-charge field is qualitative only, and I = Q : t is applied to a spark (about 1 µC in about 1 µs gives about 1 A, correct).
- Hash 2c42dfb495b62892 (`--lang fi-easy`) at both the start and the end.
