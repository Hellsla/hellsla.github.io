VERDICT: PASS
CONTENT-HASH: 3ed05eb2f94190bd
SCOPE: delta added-exercise from fef03702a714bcbf base 9c37f44451b9

## Blocking
None.

## Polish
None.

## Checked
- Delta review: only the added L1-09, L1-10, L2-11 and L2-12. Hash identical at the start and the end.
- L2-12 recomputed: 12 · 2π · 130 kHz · 0.090 µWb = 0.882 V, so 0.88 V to two figures; below 1.0 V, so the phone does not charge.
- L2-12 mistakes recomputed: 5.88 V (flux at 4.0 mm), 0.0735 V (one turn), 0.140 V (no 2π); each feedback names the right error. Flux ratio 0.090 : 0.60 = 15 %, as in the check.
- L1-09: alternating current, changing flux, induced voltage; the direct-current, electron-transfer and thermal-radiation options are wrong with right feedback.
- L1-10: N and f are fixed, so a smaller peak flux gives a smaller e0; one correct option.
- L2-11: with a settled direct current the flux is constant, so there are no eddy currents; the wording 'by induction once the current has settled' excludes the switch-on transient and resistive heating of the coil.
- Options, tolerances and figures have the same structure as the Finnish set (compared by script); every numeric key agrees with answers.py.
