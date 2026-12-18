VERDICT: PASS
CONTENT-HASH: 55b979e0492a8589

## Blocking

## Polish
- inquiry.json simulaatio.howto — the text says "Lopputila kertoo neljästä tapauksesta yhden: …", and sim-spec.md asks for a one-line case explanation under the canvas, but the readout in sim.js (lines ~892–894) shows only T, ice left and the three heats. The physics is right, because the case can be inferred from T and the ice mass, but the box and the spec promise a line that is not there — either add the case line to the readout (through lang `sims.<name>`) or reword the howto as "Lopputilan lämpötilasta ja jään massasta näet, mikä neljästä tapauksesta toteutuu".
- sim.js cube size — `side = min(40, 36·sqrt(iceNow/0.5))` caps at 40 px, so in case 3 with more than about 0.62 kg of ice the cube area is no longer proportional to the mass. Nothing claims it is to scale, so this is cosmetic only.
- inquiry.json siirto hint 3 — "J/kg" is plain text after a number. Write it in LaTeX.

## Checked
- Recomputed in one script, with my own model, every number in lesson.md, the figures, inquiry.json and exit-ticket.json: 79,7 K/kg; 24,7 g/0,375 kg; 25,1/2,1/35,5 kJ; threshold 26,57 °C; 40,07 °C at 80 °C; example 6,05 °C (19,3 °C without fusion, energy check 18,8 kJ on both sides); 15 °C misconception; ennuste-2 5,9/18,5/12,6 g, 31,4 kJ, 81,5 g; koe-1 62,4 g and 10,1 °C; virhe −25,6 °C and 0,225 kg; siirto 39,9 g with mistakes 43,9 and 438; tarkistus-2 40,06 °C with mistakes 56 and 35; exit ticket 66,8 kJ and 12,5 g. All agree.
- The graph's pixels are to scale: threshold at x = 252,8, the line's end at y = 69,6, the black dot at 20 °C. The energy-bar and before-after captures match their numbers.
- Boundary cases follow the guardrails: Q_v ≥ Q_j means all the ice melts, and at equality T = 0 °C exactly. Q_j,läm ≤ Q_v < Q_j means ice remains at 0 °C. Partial freezing and complete freezing (T < 0 °C) are both kept, and the theory, summary, pysähdy items, feedback and sim boxes are consistent.
- sim.js solve(): all four cases are correct, including the case-4 balance (verified numerically) and the Q_end of each case. stateAt() reproduces Tf on both sides, and the mixed thermometer conserves energy.
- The model box states the assumptions (insulated vessel, the constants, illustrative time constant 1,8 s, model values rather than measurements). The bar scales of 50/100/250 kJ cover the slider range (at most 209 kJ).
- koe-1 and koe-2 isolate their varied parameter. Their locked keys and the measured keys Tf and iceLeftG are in simState, and the slider step of 0,5 °C brackets 26,5–27,0 °C.
- Exactly one correct option in each choice item, and every distractor's feedback is right. The check-c2 freezing mechanism and the "tässä tilanteessa" caveat about supercooling are fair.
- Mechanism wording follows the guardrails (vuorovaikutusenergia during melting, energy released on freezing), and the summary states normaalipaine.
- Solutions are symbolic first, with significant figures justified by the limiting datum (0,050 kg in the example, the three-figure data in siirto).
- Scope: Q = cmΔT, Q = sm and energy conservation, all inside FY3's central contents.
