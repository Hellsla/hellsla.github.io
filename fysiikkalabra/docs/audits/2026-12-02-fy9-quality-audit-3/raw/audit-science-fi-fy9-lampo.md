VERDICT: FAIL
CONTENT-HASH: 72129cac0a084efb

Audit (full), unit fy9-lampo (fi), round 1. Hash from `units.py hash fy9-lampo`; the same at start and end (`practice.py hash fy9-lampo` gives the empty-input hash for a unit and was not used).

## Blocking

1. **Major, A: s5 b, mug argument (solutions.md, "Vastaus").** The text says: "Jos muki ottaisi lämpöä … erotus $1890\,\text{J}$ vaatisi mukilta noin $1890\,\text{J} : 25{,}7\,\text{K} \approx 73{,}5\,\text{J/K}$". The 25,7 K is the cooling of the water and the mug, $40{,}0 \to 14{,}3\,{}^\circ\text{C}$. A mug that cools by 25,7 K gives energy to the ice; it cannot take it. My recomputation: with mug energy $Q_\text{m}$ released, $s_\text{ryhmä} - s_\text{tosi} = (c_\text{j}m_\text{j}\Delta T_\text{j} - Q_\text{m})/m_\text{j}$, so leaving out the mug makes the group's result too *small*. The mug cannot explain a too-large result at all. The conclusion ("Muki ei selitä eroa") stands, but its reason is physically wrong. The "Yleisiä virheitä" row ("liian pieni selittämään $38\,\text{kJ/kg}$:n eroa") and the rubric b conclusion detail ("sen pitäisi ottaa noin $1890\,\text{J}$") repeat the same picture. **Fix:** say that the mug cools with the water from 40,0 °C to 14,3 °C and so gives energy to the ice. Leaving it out would make $s$ too small, so it cannot explain a result that is too large; its small heat capacity is only a second reason. Change the rubric detail and the mistake row to match.

## Polish

2. **Minor, B: unit.md, Lämpötasapaino.** "Jos ei riitä, jäätä jää jäljelle ja lämpötila on tasan $0\,{}^\circ\text{C}$." The next sentence names the case where all the water freezes, but not its result, a temperature below 0 °C, so the two sentences clash. **Fix:** add "…jolloin lopputila on alle $0\,{}^\circ\text{C}$."
3. **Minor, B: s6 c.** The question asks for the share that "siirtyi … ilmaan", but the computed 40 % is all the energy that left the discs, and the rubric also counts "johtuminen navan ja vanteen kautta". **Fix:** "siirtyi levyistä pois".
4. **Minor, B/C: s6 d.** The mechanism given is only "moottorin kitka … jäähdytysjärjestelmä luovuttaa sen ilmaan". In engine braking, pumping losses are a large part, and that energy also leaves with the air pumped through the engine. **Fix:** "moottorin kitka ja ilman pumppaaminen moottorin läpi", and accept that answer in the rubric.

## Checked
I wrote one script that recomputes all 19 answers of tasks.json and every intermediate value in the solutions with my own formulas. All 19 agree within 0,1 %, and so does answers.py. The script also checks the inquiry's numeric answers and every listed mistake value (amme, juhlajaat, masto, katko, tarkistus-2, aineisto), lt-5 and tarkistus-3. The other items checked:
- s3: least-squares slope 0,1326 g/W, $r = 2{,}26\,\text{MJ/kg}$, $P_\text{h} = 69\,\text{W}$; the single run is 12 % too high.
- The kayra figure is to scale (21/355/774 kJ).
- The catalog endpoints of fy3-6/heating-line and fy3-7/melting-curve; the last segment of melting-curve gives $c = 4{,}18\,\text{kJ/(kg·K)}$.
- Points add up (15, 15, 20, 15, 15, 15, 14, 16).
- Significant figures, scope (FY2–FY4 only), labelled example data, guardrail wording (no "lämmöksi"; vuorovaikutusenergia; net transfer), and exactly one correct option in every choice.

## Scores
- **1 Physics and mathematical correctness: 3.** Every number is right and the theory is correct. One A error sits in a side argument of a solution (finding 1), and there are two or three B findings. Read literally, the rubric would give 2 for the A error, but nothing taught or graded numerically is wrong.
- **6 Experimental reasoning, physics of models and uncertainty: 4.** s3 is exemplary: the fit is not forced through the origin, the intercept is interpreted and the extrapolation is justified. s5 is weakened by the mug argument.
