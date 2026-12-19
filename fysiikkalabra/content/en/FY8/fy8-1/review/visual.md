VERDICT: PASS
CONTENT-HASH: e3d8f55c5606cd4e

## Blocking

## Polish
- [Minor] sim-1280 / sim-t50 canvas — the "hf" label of the photon beam still sits close to the wavy arrows when many photons are in flight (carried from the previous report) — move it a few px outward.
- [Minor] inquiry Tutki, experiment 1 — "Record the readouts at at least two intensities" (the lab-1280 capture shows "at least two intensities, for example": check the wording once more) — keep one "at" only.

## Checked
- Delta (sim.js: the canvas drawing restyled with gradients, shadows, glass highlights and white-edged photons; the energy bars get a sheen).
- Opened: sim-390, sim-1280, sim-t50-390, sim-t50-1280, lab-1280.
- The tube, plates, lamp, photon arrows, electrons and the energy panel stay clear at 390 and 1280 px. Colours keep their meaning: photon by wavelength, electrons blue, W grey, E_k,max blue. LaTeX labels ($\lambda$, $hf$, $E_\text{k,max}$, $W$, $e^-$, sodium) and the axis with eV are unchanged and legible. The white edge keeps the photon arrows readable over the lit beam. The glass highlights do not run behind the labels. Moving frames at t50 show the electrons clearly distinct from the background.
- Page layout around the sim, the three closed boxes and the readout are unchanged; no clipping or overflow seen.
- Figures 1–4, text and exercises were not changed by the diff and were not reopened.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
