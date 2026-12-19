VERDICT: PASS
CONTENT-HASH: 66499c173d4f6da3

## Blocking
(none)

## Polish
- inquiry.json simulaatio `text` — the lead under the controls runs to about 35 words, over the 30-word limit of CLAUDE.md "Lesson page" 4 — cut to "Close and open the switch, change the batteries and lamps, and measure the charge through points $A$ and $B$."
- inquiry.json pred-1 / exp-1 — $Q_A = Q_B$ is built into the model (the sim's own `model` text says so), so the table can never refute "the lamp uses up current"; only the moving dots can — add to the explain model answer or the `reflect` prompt one line saying that a real ammeter before and after the lamp gives the same reading, so the evidence is not only the program's arithmetic.
- lesson.md "Typical values" — the circuit-board photo (capacitor, 6.3 V) and the two tables go beyond the slot's goals and add reading load to an already full lesson — shorten the caption to what the picture shows for this chapter, or move the tables to a closed box.
- lesson.md "Electric circuit" — "electromagnetic disturbance" is used (also in check-1 feedback) without a gloss — add "a change of the electric field that spreads along the wire" or say "the change spreads along the wire at a very high speed".
- inquiry.json exp-2 question — only one question follows two lamps; a short prompt to compare lamp brightness (already asked in the intro) is not recorded anywhere — add "...and what did the brightness tell about the current?" as a hint-free second check or in the criteria.

## Checked
- Hook question is answered by the experiments and the theory only after the student has predicted (gating tested).
- Slot goals met: voltage, current, closed circuit, symbols, diagram drawing (virhe, check-3); nothing beyond except the photo.
- pred-1 and pred-2 are arguable before evidence; each wrong option's feedback repairs its own misconception; none of the options is named by letter.
- exp-1 varies only batteries, exp-2 only lamps; locked parameters are visible at 390 px; min 2 rows before reveal.
- Sim at 390 and 1280 px: picture, switch, readout ($U$, $t$, $Q_A$, $Q_B$) are legible and nothing is clipped; boxes behind Käyttöohje, Mallin oletukset, Laskennan selitys.
- Figures: symbols figure (open/closed switch distinct) and the three check-3 diagrams are legible at 274 px, one error each, no answer in the alt text of the virhe figure.
- Worked example has seven stages, one step each; solutions symbolic first, with reasonableness checks.
- Transfer task (scooter, kJ) has three progressive hints and real mistake feedback (minutes, charge as energy).
- Exit ticket tests the core ideas (conductor/insulator, $U = E : Q$, direction of current vs electrons).
- English reads correctly; units are in LaTeX; the sim's numbers are called model values.
