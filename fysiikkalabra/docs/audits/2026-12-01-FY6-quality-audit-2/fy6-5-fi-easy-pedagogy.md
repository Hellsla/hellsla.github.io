VERDICT: PASS
CONTENT-HASH: f4b7d6175c40087d

Packet-only review. No captures or simulation were opened. Layout and legibility were not judged.

## Blocking
(none)

## Major
1. `lesson.md` "Kierros silmukassa", last sentence: "Vastuksen R₁ jännite on 3,0 V ja haaran jännite on 6,0 V. Siksi rinnakkaisten haarojen yli on sama jännite." This is a non sequitur. The text gives no I₁ = 0,30 A, so the student cannot see where 3,0 V comes from. The equal branch voltages follow because both loops contain the source and R₁. Fix: "Kummassakin silmukassa on lähde ja R₁. Siksi $9{,}0\,\text{V} - 3{,}0\,\text{V}$ jää kummankin haaran jännitteeksi: haarojen yli on sama jännite." Also give $I_1 = 0{,}30\,\text{A}$ or point to the figure's values.
2. `lesson.md` "Yleinen virhekäsitys", paragraph 2, discloses the "Etsi virhe" task before the student acts. It uses the same circuit and the same wrong calculation ($9{,}0\,\text{V}:30\,\Omega = 0{,}30\,\text{A}$), and it gives the correct $6{,}0\,\text{V}$ and $0{,}20/0{,}10\,\text{A}$. The box is closed but sits before Sovella. Fix: give the misconception box a different example, for instance R₂ = 20 Ω, or keep it general without numbers.
3. `lesson.md` "Esimerkki": the worked example's circuit has no figure. The student must build the picture from prose with points B and the loop. The theory figure has different values. Fix: add a circuit figure with R₁, R₂, R₃, B and the 12 V source, with no answer values, under the problem.

## Minor
- `lesson.md` "Lintu johdolla": "Ihmiselle tilanne ei ole vertailukelpoinen." and "valokaari" are hard for S2 students. Fix: "Ihmisen ei pidä koskea johtoon. Valokaari eli kipinäkaari voi syntyä jo ilman kosketusta." Also: "Lintu on rinnakkainen haara jalkojen välissä olevalle pätkälle" becomes "Lintu ja jalkojen välinen pätkä ovat rinnakkaiset haarat."
- `inquiry.json` `virhe`: the third distractor ("0,15 A kummassakin") does not match the student's calculation shown (0,30 and 0,15 A), so it is not a believable error. Fix: make it "I₂ = I₃ koska molempien jännite on sama", which is a real confusion between same voltage and same current.
- `inquiry.json` `tarkistus-1` tests the series current, which is the prerequisite's idea (luku *Vastusten sarja- ja rinnankytkennät*). The Kirchhoff junction law and the potential graph get no concept check. Fix: replace it with a junction-law case, or keep it as retrieval and add a graph-reading choice.
- `lesson.md` example stage 5: the chain starts with a bare `\frac{1}{R_{23}} = …` row. Start it with the quantity, as the house rule says.
- `lesson.md` "Potentiaali" paragraph 2 is about 130 words. Split it before "Kuvan piirissä pisteet B ja C".

## Checked
- Learning path: prior knowledge, then junction law, potential and loop law, then example and exercises. It covers the slot's three goals and no more.
- Predictions: both can be refuted by the sim (koe-1 varies only R₃, koe-2 only the probe). Wrong-option feedback repairs the misconception, and the option letters are not referred to.
- The hook question is answered in Teoria and by `siirto` (1,92 mV). The reflect item is optional.
- Workload is about one lesson: koe-3, the reflection and check 3 are optional.
- Example: seven stages, symbolic first, with a reasonableness check using both laws.
- Exit ticket: tests the junction law and the loop law and is answerable alone.
- Finnish: no hard-word problems beyond those listed. Units are in LaTeX.
- Not judged: the exercise set, as the packet instructs.

## Scores
Dimension names are not in the packet. I scored by the packet's six judgement points.
- 2 Learning path and prediction/investigation fit: 4. Two refutable predictions and a clear path. Finding 1 is a reasoning jump.
- 3 Lesson form and figures: 3. The example has no figure and two theory paragraphs are long. Legibility was not checked.
- 4 Tasks and checks: 4. Good feedback, but premature disclosure (Major 2) and a weak distractor in `virhe`.
- 5 Finnish and reading level: 4. Clear, with a few hard words (Minor 1).
- 6 Phone usability: not assessed (no captures). The mechanics are tested elsewhere.

Findings: Critical 0, Major 3, Minor 5.
