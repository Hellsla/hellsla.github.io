VERDICT: FAIL
CONTENT-HASH: fc63c19048094b74

All 20 numeric answers recompute from the task text with my own formulas (answers within 0,02 %, every mistake value at least 10 % from the answer). The MAFY values are used: c of water 4182, s 333 kJ/kg, r 2260 kJ/kg, c of Al 896. p-6 reads 4190 from the figure, a small P9 difference. The figure values match the catalog (c-bars, heating-line 20→60 °C in 180 s, melting-curve 20/220 kJ for 0,60 kg, length-graph 3,0 mm over 50 K, energy-bars 25/5/60 kJ). No figure prints an answer. The boundary case in p-23 is stated exactly (ice is left and the temperature is 0 °C). fi, en and fi-easy agree in numbers, correct flags and mistake values. One physics error and two assessment errors remain.

## Blocking
- **p-15 (A, causality and consistency), fi/en/fi-easy:** the correct option's feedback says "Lämmin ilma nousee ja kuljettaa lämpöä kasvoille" (warm air rises and carries heat to the face), and the solution says the arrow curves down to the face with the room air. This teaches that a fire's warm air flows sideways to the face. In fy3-12 (check-c2) this same figure, fy3-12/opt-conv, is the wrong option, with the feedback "Tulen lämmittämä ilma nousee ylös, savuhormiin, eikä virtaa sivulle kasvoille". Task p-16 in this bank says the face is warmed by radiation. Fix: keep the question about what the drawn arrow shows, but correct the feedback and the conclusion. For example: "Kaareva ilmavirta on konvektion merkki. Todellisuudessa tulen lämmittämä ilma nousee ylös, ja kasvot lämpenevät pääosin säteilystä (tehtävä p-16)." Or change the situation or the figure.
- **p-10 and p-25 (assessment):** the solutions round to 170 kJ and 22 °C, which is right for two significant figures. Against `answer` 166.5 and 22.47 these are 2,1 % off, so a student who gives the solution's own answer gets "Lähellä". Fix: `tolerance` 0.03 (or `answer` the rounded value).

## Polish
- p-9: the feedback for the second option says "Lämpötila mittaa juuri liike-energiaa". Write that it measures the particles' mean kinetic energy, which in a solid is mainly vibration (guardrail "Temperature").
- p-13: "sidosten purkamiseen" (breaking the bonds) is better as "hiukkasten välisten vuorovaikutusten": the bonds inside a molecule do not break.
- p-19: the mistake 883238 is Q · 2, with the power in kW. With 1,2 kg the answer has two figures, so 220 s, not 221 s.
- p-22: the solution assumes "Eristetyssä astiassa" (an insulated vessel), but the task does not say so. "Loppu … sulattaa jäätä" implies it, but one word in the task would help.

Checked: every numeric answer, tolerance and mistake value (recomputed); every option and feedback; Q = cmΔT is used only without a change of state, and the solutions say so; the two-stage solutions and the heat balances (symbolic first); units and the kelvin/celsius difference; the three languages.
