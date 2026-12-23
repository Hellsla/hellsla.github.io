VERDICT: FAIL
CONTENT-HASH: 587119ed1bf84968

## Blocking
- lesson.md:85 — A (internal consistency): the text asks between which limits $Q_\text{v}$ falls, but the lesson defines this heat as $Q_\text{w}$ (line 41 onwards); $Q_\text{v}$ is defined nowhere in the English text — write $Q_\text{w}$.
- lesson.md:87, 90 and 96 (figure `states`) — A (internal consistency): the axis is labelled $Q_\text{v}$ and the lowest limit $Q_\text{i,warm} - s m_\text{v}$, while the text, the summary and the simulation use $Q_\text{w}$ and $m_\text{w}$. The figure's main quantity therefore cannot be matched with the cases above it. The aria-label also keeps Q_v, Q_j, Q_j,läm and m_v — translate the subscripts through figures.json ("v": "w", as en/fy3-6 does) and use Q_w, Q_i, Q_i,warm and m_w in the description (figures.json:19).

## Polish
- lesson.md:53, lesson.md:156, inquiry.json:290, figures.json:13 — 'have time to melt' names time as the limit, but energy is — 'there is not enough energy to melt all the ice'.

## Checked
- Recomputed with my own balance: 6.05, 10.07, 40.06 and 40.07 °C; ice left 24.7, 62.4, 5.9, 18.5 and 224.7 g; limit 26.57 °C; lemonade 39.9 g (mistakes 43.9 and 438).
- The four cases and their boundaries agree in the text, the summary, the calculation box and solve() in sim.js.
- Bars 25.1, 2.1 and 33.4 kJ and the T(T_w) graph are to scale; ice area 4 : 1 in the before-and-after picture.
- Each choice has exactly one correct option; the feedback numbers are right.
- Both experiments vary one quantity; simState gives Tf and iceLeftG at those values.
- The simulation keeps ice at or below 0 °C and liquid water at or above it; its labels use m_w and T_w.
- Figures 2–5 and the simulation viewed at 390 px; sim.js was read, not run. Hash the same at the start and the end.
