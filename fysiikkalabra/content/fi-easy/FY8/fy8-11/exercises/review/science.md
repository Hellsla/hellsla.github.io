VERDICT: PASS
CONTENT-HASH: 20fb04851b644f0e

## Blocking
(none)

## Polish
- exercises/solutions.md:143 (L2-01) — "kolme merkitsevää numeroa, kuten ajassa 365 d" (carried over, not in this diff): a time span the task sets is exact by the guardrail, so it is not the limiting datum — say that three figures are enough. The value 1.51 kg is right.

## Checked
- Read every hunk of the fi-easy diff. Course rules, brief, figure code and guardrails were read in the Finnish packet only. Unchanged tasks were not re-read.
- L3-06 text: "one radionuclide" is now its own sentence; the condition for a single half-life is kept, and the data, question and answer are unchanged.
- L2-02 formula line: comma only. The "antavat" correction in L3-04 is grammar only; the two points give slope -0.0227 1/a against the fit -0.0229 1/a, so the sentence is true.
- L3-04 and L3-06: the removed "L3-03" pointers leave the claim standing alone; recomputed 24 100 a · log2(1000) = 240 175 a, about 240 000 a.
- L3-05 "Given": "another reactor" replaces the pointer to L3-01; the listed data are the task's own, so nothing is lost. A search found no other task-id pointer left in the set.
- Recomputed with own formulas: L3-01 4.526 kg, L3-02 8.944e37 1/s, L3-04 30.3 a and 249.7 a (own least-squares fit), L3-05 1536 MW, 1029 MW, 543.0 kg and 1.54e6 t, L3-06 49.83 h and 45 kBq at 20 h.
- answers.py: only two comments changed; both now match the computed values (the previous report's polish item is fixed).
- answers.py run: every stored numeric answer agrees within its tolerance; numeric answers are the same in the three languages.
- Figures not re-rendered: no figure is in the diff.
- Hash the same at start and end.
