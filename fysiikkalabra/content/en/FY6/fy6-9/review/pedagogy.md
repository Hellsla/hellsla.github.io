VERDICT: PASS
CONTENT-HASH: 90e4a23d78db9ecb

## Blocking
None.

## Polish
- lesson.md "The charging circuit", stop-and-think: "is smaller than the emf $E$ of the battery" while the chapter says "source voltage" everywhere else — "is smaller than the source voltage $E$ of the battery".
- lesson.md "Energy in charging": "In real devices it often stays below $100\,\%$, because part of the energy taken does not go to the defined useful purpose. In charging this always happens" is muddled — "In charging the efficiency is always below $100\,\%$, because the current heats the resistances $R$ and $R_\text{s}$."
- figure `lataus` (fig. 4, en): the curve runs through the label "charging current $I$" (contact-1 #6) — move the label above the curve.
- simulation graph (lab-1280-1): the faint curve shows the whole falling current at $t=0$, so Experiment 1's outcome is visible before any reading — draw it only up to the present instant (the prediction comes earlier, so not blocking).

## Checked
- Packet read through the sim-spec (the screenshot table's rest and the brief skipped as identical to the fi packet's): path, slot goals, predictions with option feedback, experiments, explain tasks, 7-stage example, checks, exit ticket.
- Previous Blocking fixed: the hook no longer says the current falls; koe-2 is now a core task.
- English terms (disposable/rechargeable, source, nominal and terminal voltage) match the figures.
- Captures opened (en): contact-1, -2, -4 and lab-1280-1; no clipping seen in them.
- Not checked: the packet says check_lesson.py had not been run; I did not run it or drive the simulation; contact-3, tarkista and exercise captures not opened; exercise set not reviewed.
