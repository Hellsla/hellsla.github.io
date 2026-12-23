VERDICT: PASS
CONTENT-HASH: 3cfc3db5088394e2

## Blocking

## Polish
- [Minor] lessons/FY3/fy3-1/sim.js (sim-390, sim-1280, default 10 kg on Earth): the proportional G arrow is only about 4 px and sits on the weight's rim, so it reads as a red dot with a detached "G". It is clear at large weights. Fix: keep the length and tail; give the small arrowhead a thin white outline and move it clear of the rim ellipse.
- [Minor] lesson.md, Summary scene aria-label: "spring balance", while the chapter's term is "force meter". Fix: "hangs from a force meter".
- [Minor] assets/pics/fy3/fy3-1-scene.webp, for science: the description says the extensions are drawn to scale (one sixth), but the total spring lengths are about 1 : 3 and no unloaded length is shown. Check, or drop "drawn to scale".

## Checked
- sim-390, sim-1280 (with zoomed crops of the force meter): dark pointer without head, G arrow, readout; nothing clipped.
- contact-1, contact-3: opening, figures 1-4, example, experiments, lab-1280, theory layout.
- fy3-1-sim-korjattu.png (docs/audits, the author's render: Earth and Mars 10 kg, Mars 100 kg): long arrow stays on the canvas.
- open-tarkista-1280-1 and -2, theory-1280-3; scene webp opened directly (the Summary is collapsed).
- inquiry.json reflow (Find the error feedback): no capture shows it open; judged from the source and the build's handling of the closing period (mathlayout.with_punct).

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 5
