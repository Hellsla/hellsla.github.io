VERDICT: PASS
CONTENT-HASH: 0d7cff64468e3cb2

## Blocking
None.

## Polish
- inquiry.json:117 — "Jos himmeänä on osa lämmityksestä, sen lämmön antaa jäätyvä vesi" holds only while the ice reaches 0 °C. If all the water freezes first, part of that heating never happens — add "jos jää lämpenee 0 °C:seen asti".

## Checked
- The four final states and their boundaries agree in the theory, the simulation and the feedback.
- Recomputed: 26.6 °C, 12.6 g, 39.9 g and 40.1 °C, and the mistake values 43.9, 438 and 56. The example gives 25.1 kJ, 33.4 kJ and 24.7 g.
- Simulation run in Chromium with its own code and the plain Finnish strings, outside the built page (the page build was too slow to wait for); no script errors. 20 °C leaves 24.7 g of ice; 26.5 °C leaves 0.27 g; 27 °C gives 0.32 °C; 25 °C leaves 5.9 g with ice at 0 °C and 18.5 g at −20 °C.
- With 0.10 kg of water at 5 °C and 0.30 kg of ice at −20 °C, 31.5 g of water freezes: right.
- Figures viewed: the energy balance is to scale (25.1, 2.1 and 35.5 kJ), and the before-and-after masses are 0.375 kg and 0.025 kg.
- The mix button works from the keyboard (Enter).
- The hash was the same at the start and the end.
