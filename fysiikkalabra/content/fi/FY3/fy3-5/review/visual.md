VERDICT: FAIL
CONTENT-HASH: a072cb76bb4b68c7

## Blocking
- [Major] inquiry.json Koe 1 intro (sim-390, exp-koe-1-390-1) — the text says "*Animaatio: nopea* nopeuttaa katselua", but the control is now called *Nopeus* (options hidas/normaali/nopea (3×)); no *Animaatio* control exists any more. The same page now has two controls that both say speed: *Männän nopeus* (the variable of Koe 1) and *Nopeus* (only the playback pace). A student told to change "the piston speed" and to use "nopea" may change the wrong one and get no change in the readings — the instruction is stale and the labels are ambiguous in exactly the experiment about speed — fix: name the control *Animaation nopeus* (lang `sims.fy3-5` and sim.js, or keep the new name but update the text), and change the Koe 1 sentence to "*Animaation nopeus: nopea (3×)* nopeuttaa katselua muuttamatta lukemia". Check the English and fi-easy versions for the same stale name.

## Polish
- [Minor] sim.js — the visible note about colour and the green ring was removed; the howto still explains it, and the legend "hidas–nopea" stays on the canvas, so this is acceptable. Check that the green ring is explained somewhere a student sees without opening Käyttöohje (fine under the General UI line).
- [Minor] sim-1280 — *Nopeus* select sits lower than *Männän nopeus* and the button row wraps unevenly; align the baselines of the labelled controls.

## Checked
- Opened sim-390, sim-1280, exp-koe-1-390-1 and contact-1 (the hero, figures 1–4, the worked example, stages Pohdinta, Ennusta and Tutki). The webp figures look unchanged in contact-1: consistent palette, legible labels, nothing clipped. Their change is teacher-approved.
- The button rename *Alkuun → Alusta* is consistent in the captured sim and in the Koe 1 and Koe 2 texts.
- Koe 2 and the rest were read from the diff; no layout damage is visible in the opened captures.

## Scores
illustrations 5 · typography 5 · Finnish 4 · accessibility 4
