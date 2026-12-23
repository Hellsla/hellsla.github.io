VERDICT: PASS
CONTENT-HASH: b12e5f131a931c8e

## Blocking
None.

## Polish
None.

## Checked (delta, 2026-12-23)
- Round 1's blocking item (restoring the flow with the tap) is fixed: the flow is set with the nozzle size, the tap is ruled out with the right reason, and the fallback lets the flow vary, measured at each height.
- Recomputed for a constant flow of 0.080 kg/s: with a fixed nozzle and a tap the jet power stays 0.64 W at 1.0-2.0 m; with a smaller nozzle at each height it follows P_o (0.78 to 1.57 W). A smaller nozzle higher up is the right direction.
- Agrees with the equipment line (tap or nozzles), the P_o model and the uncertainty section. Prerequisites fy6-6 and fy6-2 match each `why`.
