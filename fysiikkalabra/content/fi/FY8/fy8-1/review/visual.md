VERDICT: PASS
CONTENT-HASH: 5917c15ffaa7284e

## Blocking
(none)

## Polish
- [Minor] sim 390 px — energy-bar tick numbers and the "natrium" label stay small on a phone, but legible. Optional: larger tick numbers.
- [Minor] sim — the soft shadows and gradients add depth; keep them subtle so the colour semantics (photon purple, electron blue, metal grey) stay primary, as they are now.

## Checked
- Delta: sim.js restyle of the tube, plates, lamp, photons (white edge), electrons (spheres with trail) and energy bars (sheen, shadow); no text, label or formula changed.
- Opened fy8-1-sim-1280 (initial state), fy8-1-sim-t100-1280 (running) and fy8-1-sim-t50-390 (running, phone): tube, plates, lamp and bars render without clipping; wavy photons stay legible on the light beam and the glass; electrons distinct from the background; bar outlines and LaTeX labels (hf, W, E_k,max, axis E (eV)) intact and upright units; readout, sliders, selects and closed boxes Käyttöohje, Mallin oletukset, Laskennan selitys unchanged; no overflow at 390 px.
- Other figures, stages and exercise captures not opened (outside the diff).

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
