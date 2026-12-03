VERDICT: PASS
CONTENT-HASH: 5665803cb45c82e0

## Blocking

None.

## Polish

1. investigation.md, "Käsittele tulokset" question 2 asks the velocity "lopussa, kun hissi on taas pysähtynyt". The extension and the Loppunopeus bullet define v_loppu at the moment the lift stops. A student reading "lopussa" as the end of the recording (after the rest period) gets a drifted value. Fix: say "hetkellä, jolloin hissi pysähtyy" in question 2, matching the later definition (Minor).
2. The Loppunopeus bullet: t_loppu is "laskennan kesto alusta", which includes the initial rest period. The formula is correct, but a student may take only the travel time. One clause ("alusta eli mittauksen alusta, lepojakso mukaan lukien") would prevent it (Minor).
3. The sentence "Alaspäin kulkiessa arvo on negatiivinen, ja matka on sen itseisarvo" is clear. A downward trip also gives a negative v_loppu, and the bullet uses |v_loppu| in the distance error but not in the earlier "virhe on δa = v_loppu/t_loppu". The sign is consistent, so only a short remark that the sign carries the direction is missing (Minor).

## Checked

- Reading s from the distance column at the stopping moment: given with its reason (the end rest period keeps growing from zero-point error), the `integral("v","t")` expression, and the downward case. A 16-19-year-old can follow it. It also fits the prediction question 3 and the "Miksi pieni virhe kasvaa" box (δa·t, ½δa·t²).
- Extension: v_loppu/t_loppu defined at the stopping moment, the hint box repeats it, and the assumption of a constant error is tested (alun ja lopun lepojaksot differ, tilting). The floor-count task (slope vs. storey height, overlapping intervals "sopusoinnussa") is genuine reasoning.
- Prediction before measurement; support is staged OO/I; the independent track still has the extension. Workload is realistic for a FY10 investigation (about one lesson plus a report).
- Safety and lift permission are prominent; teacher.md has real misconceptions and preparation.
- Figures: the ryöminta figure (390 px capture) shows v_loppu with a dashed versus solid line, and colour is not the only cue (dash and legend). The figures carry model shapes only, with no data that gives the answer. The aria-labels are good. No figure redraw proposals (FY10 limit).
- The phone captures show a readable single column, and the table and formulas fit. Finnish is natural, with LaTeX units.
