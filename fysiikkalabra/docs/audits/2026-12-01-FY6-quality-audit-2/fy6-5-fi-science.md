VERDICT: PASS
CONTENT-HASH: e32cb3f3905b9185

## Blocking

## Polish
- lesson.md:212 — Minor (wording, not an error). "Lähteen nousu $+9{,}0\,\text{V}$ on yhtä suuri kuin vastusten laskujen $-3{,}0\,\text{V}$ ja $-6{,}0\,\text{V}$ yhteismäärä": read literally, +9 V equals −9 V. Fix: "… yhtä suuri kuin vastusten laskujen $3{,}0\,\text{V}$ ja $6{,}0\,\text{V}$ yhteismäärä", or "nousun ja laskujen summa on nolla".
- lesson.md:321 (Tiivistelmä) — Minor, near B. "Siksi lähteen jännite jakautuu silmukan vastuksille" holds only for a loop with one source. The theory (l. 178) says "Yhden silmukan piirissä", but the summary leaves that out, and the exercise set has a two-source loop (L3-04). Fix: "… lähteen jännite jakautuu silmukan vastuksille, kun silmukassa on yksi lähde".
- inquiry.json `ennuste-2`, the fourth option's feedback — Minor. "potentiaali laskee vähitellen vastus kerrallaan": "vähitellen" suggests a gradual fall, against the step model of the correct option. Fix: "potentiaali laskee portaittain, vastus kerrallaan".
- inquiry.json `kertaus` — Minor. The assumed $4{,}0\,\text{V}$ across the bird is hypothetical ("Oletetaan … olisi"). The real value (about $2\,\text{mV}$, `siirto`) comes later, so nothing is wrong. Optionally add "(todellisuudessa jännite on paljon pienempi)" so no wrong magnitude stays with the student.
- sim.js `selG` / inquiry `values.ground` — Minor. The label "haarautumispiste B" fits the sim, but in the lesson's circuit figure B sits before the junction dot (same wire, so the same potential). Fix (optional): "kohta B (haarautumispisteen johdin)".

## Checked
- I recomputed every lesson and inquiry number in one script with my own formulas (sim defaults; koe-1 at $R_3 = 30, 60, 120\,\Omega$; the worked example; ennuste-1; koe-3; siirto and both mistake values; tarkistus-2; kertaus; exit ticket). All agree with lesson-answers.py.
- The worked example is symbolic first. $R_{23} = 20\,\Omega$, $I_1 = 0{,}30\,\text{A}$, $V_B = 6{,}0\,\text{V}$, $I_3 = 0{,}20\,\text{A}$. The rounding reason and the checks (current law, voltage law) are real.
- Potential graph: the vertical axis really is to scale (20 px/V; points at 0, 9, 6 and 0 V), and its loop F→A→R1→B→R2→E→F matches the circuit figure.
- Junction figure: the arrow shafts are 63 : 41 : 21 px, proportional to 0,30 : 0,20 : 0,10 A, as the aria-label says.
- Circuit and circuit-q figures: the + and − plates, the points A–F and the branches match the text and the sim.
- sim.js `solve()` implements the lesson's model. Moving the zero point shifts every V by the same amount. simState holds I1, I2, I3, Vp, VA, VB, VF and U1, which koe-1…3 measure. Each experiment locks everything except the parameter it varies.
- Every choice item has exactly one correct option, and every distractor's feedback gives the right reason.
- Conditions are stated: an ideal source, wires without resistance, steady currents for the current law, a meter that takes no current. Energy goes to internal energy, never "lämmöksi" (the "lämmöksi" in tarkistus-1 is a wrong option, which may keep its words).
- The bird physics: the bird is a parallel branch, $U = 1{,}9\,\text{mV}$ across its feet, and the warning about approaching a high-voltage line is right. The formula names match MAFY (Kirchhoffin 1. ja 2. laki).
- Scope: inside FY6 "vastusten kytkennät ja Kirchhoffin lait" and its täsmennykset.

## Scores
- 1 Physics and mathematical correctness: 5. I found no errors. Models, conditions, numbers, signs and figures are all correct.
- 6 Experimental reasoning (physics): 5. Each experiment varies only one parameter. Its values are called model values, and the model's limits are given in the Mallin oletukset box.
- Findings: no Critical, no Major. All five are Minor; the Tiivistelmä item is close to B (a missing condition).
