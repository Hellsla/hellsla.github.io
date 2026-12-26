VERDICT: PASS
CONTENT-HASH: c151351fbe47fb52

## Blocking
None.

## Polish
- exercises.json (L1-10, correct option's feedback) — compares 6,7 with 3, the solution (solutions.md:403) with √10 ≈ 3,2. Same result; use one limit.
- exercises.json:39 and 340 (L1-05, L2-09) — "jään lämpötila" also covers the part after 220 kJ, where the substance is water — "lämpötila".

## Checked
- Full review of the set (exercises.json, solutions.md, answers.py, figure code), read against the Finnish set; numbers match.
- All 21 numeric answers recomputed from the task texts, among them 278,9 kJ, 0,938 MJ, 333,6 kJ/kg, 14,35 K, 2083 J/(kg·K), 9,68 °C, 27,0 K, 2,264 MJ/kg, 19,9 kJ, 23,5 g; all inside tolerance.
- L2-05 and L3-04: plateau ends extrapolated from the slopes (18 and 157 s; 3,2 and 30,9 min) agree with the tables. Ordering task: 84, 167, 201, 226 kJ.
- L3-03: the loss power cancels in the difference; single runs give 2,45 and 2,67 MJ/kg, too large, for the stated reason.
- Melting energy goes into the interaction energy between particles; constant temperature needs a pure substance and constant pressure; no bonds inside molecules break.
- Word explanations added for easy Finnish (sulamispiste, tasanne, the two specific heats) are right.
- Multiple choice: one correct option each; the wrong values in L1-10 follow from the named errors.
- Figure code: melting curve (0; −16), (20; 0), (220; 0) and the gentler water slope are right for 0,60 kg; the four option curves of L1-06 match their texts.
- Hash the same at the start and the end.
