VERDICT: PASS
CONTENT-HASH: 69cd17634bcd1c0e

## Blocking

## Polish
- inquiry.json, simulation `model`: the run ends by itself at 12 m/s while the readout still shows a > 0, and the box does not say so. — Add "The simulation stops when the speed is 12 m/s."

## Checked
- The packet says full. Re-checked only what differs from the last full PASS (deae64720f3f90de): the tree before commit 1902b7c5c2 gives exactly that hash, and its diff to the current files was read whole. The rest stands on that report. Only two lines of sim.js changed.
- The run now ends when v reaches 12 m/s. Before, v was held at 12 m/s while ΣF_x > 0, which contradicted ΣF = ma.
- *Start* after the end sets v = 0 and runs again; this closes my earlier polish item. Pause and continue below 12 m/s keep v. Read from the code; the browser was not run here (the Finnish report drove the same sim.js).
- Model recomputed at 100 N, 30°, 20 kg: N = 146.2 N, a = 4.33 m/s², so the run takes 2.8 s at normal speed, long enough to see.
- forces(), the controls, the adapter and the measured keys (N, Fx, a) are unchanged and do not depend on v, so exp-1 and exp-2 give the same values.
- lesson-answers.py run: every value as in the full report. Texts, figures and force diagrams unchanged.
