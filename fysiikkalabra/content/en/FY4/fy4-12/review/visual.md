VERDICT: PASS
CONTENT-HASH: 15de5711b08a5820

## Blocking

## Polish
- [Minor] sim canvas, 390 and 360 px — the orange acceleration arrow of car A and the blue arrow of cyclist B sit over the vehicle's roof and head, so the arrow and the vehicle touch. Same as before the change and readable. Optionally lift the arrows a few pixels.
- [Minor] extra-fy4-12-jalkeen-koko-360 — the ruler's tick numbers (0, 20, 40 …) touch the top edge of lane B. Nothing is clipped. Optionally add a few pixels of space under the ruler band.
- [Minor] sim canvas — the glow under the lines is faint where A and B overlap, so the two lines are a little harder to tell apart at the meetings. The sharp markers and the dark meeting rings keep them distinguishable.

## Checked
- Extra states before and after at 390 and 1280 px: t2-kaynnissa (after 390), t3-kiihtyva (before and after 1280), t5-bussi (before and after 390, after 1280). I compared them for layout, arrows, ruler, graph and halos.
- extra-fy4-12-jalkeen-koko-360: whole simulation with controls on a 360 px phone. Readout and slider label use the decimal point (10.0 m, 4.0 m/s, -2.0 m/s, 0.0 s) and are LaTeX-set. Controls, case select and closed boxes are intact, with no overflow.
- fy4-12-sim-1280: opening state with the white graph card, the lanes and the legend.
- Not opened: the other sim motion frames, the lesson figures and the rest of the page. The diff only touches sim.js, so I judged only the drawing. The velocity arrow stays blue and the acceleration arrow orange, and the label and position layout are unchanged.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
