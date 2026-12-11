VERDICT: PASS
CONTENT-HASH: a3f204a092b56bfd

## Blocking

## Polish

## Checked
- Delta only. The hash was a3f204a092b56bfd (`--lang fi-easy`) at the start and at the end.
- inquiry.json tarkistus-2: the only change is `layout: figures` and one figure per option. The texts, the correct flag and the feedback are unchanged from the version I passed.
- opt-decay (the correct option): the curve is $I = 1{,}1\,e^{-t/1{,}6}$ in figure units. It is largest at $t = 0$ and falls steeply, then more gently, to about $0{,}002$ at $t = 10$. This matches "suurin heti alussa ja pienenee vähitellen nollaan", the lesson's charging figure and the physics of RC charging. The shape is shown only qualitatively: there are no numbers on the axes and no formula, so the scope note (no exponential function) is respected.
- opt-rise: current zero at the start and rising linearly. This matches its option text and is really wrong, as its feedback says.
- opt-plateau: a constant current that drops vertically to zero at the end. This matches its option text, and its feedback correctly says why it is wrong (the capacitor voltage grows throughout).
- opt-zero: $I = 0$ along the axis. This matches the "no current through the dielectric" misconception, and its feedback correctly separates the current in the wires from the charge that does not cross the dielectric.
- All four figures use the same axes (t 0–10, I 0–1,25, no tick values). No figure is mislabelled, and only the decay figure shows the correct behaviour, so the task still has exactly one correct option.
- The figures' alt descriptions agree with the curves that are drawn, and REUSE marks only opt-decay as revealing the answer.
- The figures.json note says only that the teacher approved the drawings. No other part of the lesson changed.
