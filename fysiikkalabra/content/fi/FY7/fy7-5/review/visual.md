VERDICT: PASS
CONTENT-HASH: 0db112225106a440

## Blocking

## Polish
- [Minor] sim.js, "liikuta itse" — when pointer updates are sparse (about every 50 ms), the unfiltered $e$ trace is a thick sawtooth at constant drag speed and the readout would flicker; per-frame updates give a clean trace — keep `v` as the actual step, but make the eased motion more even (e.g. a somewhat longer `TAU`).
- [Minor] inquiry.json, Mallin oletukset — two consecutive sentences begin "Kun liikutat käämiä itse" — write "Kun liikutat käämiä itse, jännite lasketaan käämin vauhdista, joka on enintään $0{,}5\,\text{m/s}$."
- [Minor] inquiry.json, Käyttöohje — the speed slider does not affect dragging — add "Vauhtisäädin vaikuttaa silloin vain nuolinäppäimillä siirtämiseen."
- [Minor] sim.js, "liikuta itse" — "Nopeus" stays enabled although it does nothing in this mode — disable or hide it.
- [Minor] sim.js, "liikuta itse" — nothing visible says the coil can be dragged (the ring handle is the only cue) — add "Raahaa käämiä." in this mode.

## Checked
- sim-390, sim-t25-390, sim-t100-1280: constant-speed mode, layout, labels and readout intact.
- Own temporary captures of preview/fy7-5.html, "liikuta itse" at 390 and 1280 px: drag in and out and back with sparse updates, one update per frame, and a slow whole-pixel drag (1280). $e$ follows the slope of the drawn $\Phi$; the earlier lag after a stop is gone; no clipping of labels, no page errors.
- Delta only: coil-motion smoothing. Touch hardware and keyboard stepping were not tested.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
