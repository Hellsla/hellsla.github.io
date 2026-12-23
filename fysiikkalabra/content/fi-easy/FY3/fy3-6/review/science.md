VERDICT: PASS
CONTENT-HASH: 8284ef22e9fb338d

## Blocking

## Polish
- lesson.md:14 — "Siksi hiekka kuumenee samalla energialla moninkertaisesti enemmän" compares equal masses without saying so here (the figure and pysähdy right after it do) — add "yhtä suuressa massassa" or similar.
- lesson.md:63 — "Jos kappaleen lämpökapasiteetti on suuri, kappale lämpenee ja jäähtyy hitaasti" holds at equal heating or cooling power — optionally add "samalla teholla".
- lesson.md:37 — the "jälkeen" panel shows a Q arrow beside "sama T kaikkialla", though no net heat flows at equilibrium; the arrow means the heat already transferred — say so in the aria-label or a caption at the next figure change.

## Checked
- One script with own formulas recomputed every number below; all agree.
- Worked example: Q_v 5656,5 J, c_m 374,6 J/(kg·K), 383 at 24,6 °C, lossless copper 24,62 °C, C_v 1257 and C_m 75 J/K; symbolic first, two figures justified by 4,5 K.
- Predictions: sand 26,8 °C and 8,5 kJ, water 44,0 °C and 30 kJ; 40,0 / 55,0 / 63,1 °C; one correct option each, distractor feedback right.
- Etsi virhe: 6,63 °C, unchanged with kelvins; correct 30,0 °C.
- Siirto 29,09 kg, mistakes 220 and 21,3; tarkistus-2 890,6 J/(kg·K), mistakes 768 and 501.
- Checks 1–2 (4500 and 838 J/K; 35 and 65 °C), misconception and exit ticket (9,3×; 419 kJ), pysähdy items.
- Conditions stated where used: no change of state, insulated vessel, calorimeter's own heat capacity ignored; sign convention consistent.
- Simulation run in Chromium (sim.js extracted from the packet, bare page without the site's LaTeX labels): Teq, CB, Q = QW match my values at all experiment settings and for a cold body; both temperatures end at Teq; keyboard Enter starts the run; no page errors.
- Sim diff: only the button's event handler changed; the edited assertions changed their trigger, not expected values. The experiments lock everything except the varied parameter; the illustrative time constant is declared.
- Figures: c-bars and water–sand rises to scale (ratio about 5); calorimeter values match the example. Scope is within FY3.
