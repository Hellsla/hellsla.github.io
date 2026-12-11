VERDICT: FAIL
CONTENT-HASH: 9097145484288da6

All 23 numeric answers recompute from the task text with my own formulas (script: answer within 0,2 %, every mistake value at least 20 % from the answer). The figure values match the catalog (pull-steps 25 N/10 N, kitka-pylvaat 700/300+300/500 J, graph-ab, grid 8/2/6 squares, lampoarvot bensiini 43, fi-bars 31/20,2 TWh, chain-bars 400/350/150/140 MW, tikapuut-kohteet). No figure prints an answer. The choice tasks have exactly one correct option, and fi, en and fi-easy agree in numbers, correct flags and mistake values. Three real errors remain.

## Blocking
- **p-12 (A, guardrail "Efficiency limit"), fi/en/fi-easy:** the feedback for "Hyötysuhde on aina tasan 100 %" says that in a real device part of the energy always becomes something other than useful, so the efficiency is below 100 %. The task is about an electric heater, and a resistance heater's efficiency is practically 100 %. Fix it with the guardrail's words: "Hyötysuhde on enintään 100 %. Monessa laitteessa se jää alle 100 %; vastuslämmittimellä se on käytännössä 100 %, mutta ei koskaan yli."
- **p-18 (A, mistake feedback), fi/en/fi-easy:** the feedback for the value 20 says it is the value one step away. One step right of 1 kJ is 10 kJ (the AA battery in the figure). 20 kJ comes from 2 · 10. Fix: "Tässä välien määrä kerrottiin kymmenellä (2 · 10). Jokainen väli kertoo luvulla 10: 1 kJ · 10 · 10."
- **p-28 (assessment):** the data 15 m and 20 s have two significant figures, so the right answer is 1,5 kW. Against `answer` 1.47 that is 2,04 % off, so the check says "Lähellä". Fix: `answer` 1.5 (or `tolerance` 0.03), and the solution rounds to 1,5 kW and says why.

## Polish
- p-22: the mistake 0,03 MJ comes from 2000 W · 15 s: the power was converted and the time was not. Drop "ja tehoa watteiksi" ("and the power to watts").
- p-15 Järkevyys: 20,2 TWh is about two thirds of 31 TWh. It is not "hieman alle" (slightly below) the nuclear bar.
- p-20, p-24, p-26: the answers have three figures (4,85; 3,25; 31,5) but the data have two. The 2 % check accepts 4,9, 3,3 and 32, but the solutions do not say why they round.
- p-11 uses the FY2 figure grid, whose loss arrow is labelled "lämpö". FY2 allows that word, and the task text uses the right words.

Checked: every numeric answer, tolerance and mistake value (recomputed); every option and feedback; the solution chains (principle first, symbolic before substitution in the tier-2 tasks); conditions (no air resistance and no friction are stated where they are used); units; MAFY g = 9,81; heat wording (guardrail heat-into); the three languages.
