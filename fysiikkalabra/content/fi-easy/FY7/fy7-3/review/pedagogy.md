VERDICT: PASS
CONTENT-HASH: 2e7ac81231f6c4cf

## Blocking
(none)

## Polish
- inquiry.json tarkistus-1 (figures opt-wire-*) — the compass needles are drawn with a red and a blue end, and the answer depends on the red end being the north end. The picture has no key for it. The lesson's wire-field figure says it only in its description. Fix: put a small $\text{N}$ on the red end of one needle, or add "punainen pää on neulan pohjoispää" to the prompt.
- inquiry.json ennuste-2 (figures opt-axis-*) — the graph options have a common y-axis $B/B_\text{keski}$ with the dashed line at $1$, which makes the comparison easy. The x-axis has only "keski" and "pää" and no unit. That is enough for a prediction, but "pää" is a place and not a number, so write in the description that the axis goes from the centre to the end of the coil along the axis.
- inquiry.json ennuste-2 — the graphs are an unfamiliar representation for S2 readers (a function of place). A short line in the prompt, "Kuvaajat näyttävät, miten kenttä muuttuu akselilla keskeltä päähän", would help a first-time reader.
- inquiry.json mittaus — the task is heavy for an easy-Finnish lesson (fit, unit conversion, a power of ten as the answer format, then an uncertainty task). It is on the core path through LOPS "Kokeellisuus", so it stays, but the answer format "$\ldots \cdot 10^{-6}$" is a known stumbling block. The mistake feedback names it well.

## Checked
- Learning path: the opening question (why a crane magnet can be switched off) is answered by the coil, the iron core and the domains. The slot's goals are all met (field of a wire, coil, right-hand rule, electromagnet, the measurement of $B$ in a coil).
- Predictions can be refuted by koe-1 and koe-2: ennuste-1 (a stretched coil halves $B$) and ennuste-2 (the field at the end is half). Wrong options repair real misconceptions (total turns instead of turn density, "homogeneous to the very end", "zero outside").
- Picture options in ennuste-2: four distinct graphs in the same scale. Legible at 390 px (capture #22), they need the picture to answer, and they do not reveal the answer.
- Picture options in tarkistus-1: four needle layouts around the wire, legible at 274 px wide (captures #14–#17), distinct, and the wrong ones show real errors (clockwise, radial, all the same).
- Variable control: koe-1 varies only $l$, and locks $I$, $N$ and $x$.
- The worked example has seven stages, and it does not repeat the transfer task. The sanity check compares with an estimate.
- The measurement task has the figure coil-fit, a table and a fit. Its feedback repairs unit errors.
- Exit ticket tests turn density (the product $NI$) and the right-hand rule for the coil.
- Finnish: terms agree with the glossary and cases after number and unit are right.
- Exercises were not judged (a separate packet).
