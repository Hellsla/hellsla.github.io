VERDICT: PASS
CONTENT-HASH: a22a7e9a47701acb

## Blocking
None.

## Polish
None. (The earlier hp-kpa step 7 item is fixed.)

## Checked
- `rutiini-hash` was the same at the start and the end: a22a7e9a47701acb.
- Text-only delta, judged from the diff: no number, range, formula or `{{…}}` placeholder changed, so the earlier recomputation of all rows was not repeated.
- hp-kpa step 7: "vain muutama metri tai vähemmän" / "only a few metres or less" now fits every context, including the 0,2–0,6 m tanks. The reason is right: about 10 kPa per metre, and the maximum of 35,3 kPa (about 3,6 m of water) is below 101 kPa.
- hp-syvyys `torni`: the water causes the pressure in the pipe and the depth is measured from the water surface in the tank. This is the correct $h$ in $p=\rho g h$, whatever the shape of the pipe, and it agrees with the question "syvyys veden pinnasta".
- fi, en and fi-easy say the same in both places.
