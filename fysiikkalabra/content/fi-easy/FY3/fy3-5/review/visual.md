VERDICT: PASS
CONTENT-HASH: 26f1402948dd94df

## Blocking

## Polish
- [Minor] sim canvas at 390 px (fy3-5-sim-390.png) — the "hidas ▮ nopea" legend sits close to "energia (J)" and the axis title; it stays legible, no change needed unless the canvas is touched again.

## Checked
- Note: the packet and the shots are stamped 26f1402948dd94df, but `reviews.py hash` now gives 96abc4dbab75b678 (the branch merged main after the packet). The diff is sim.js only; I also took a fresh capture from preview/ to see the bars.
- contact-1.png (triage); fy3-5-sim-390.png and fy3-5-sim-1280.png (background, card, cylinder, piston, spheres, legend frame); fy3-5-lab-1280.png and fy3-5-exp-koe-1-390-1.png (sim beside the experiments and in the stage).
- Fresh captures of a pushed state (V = 75 %, 1280 and 390 px canvas): the bars with shadow, outline and highlight, the values "+13,1" and "+13", the card with the tick numbers left of the axis.
- Delta covers the canvas graphics only: the wall and window light, the white bar card, the shaded spheres with glow, the legend frame, the bar outlines. The labels are still LaTeX, the decimal comma shows on the Finnish page, and Q, W and ΔU keep their colours and a text label each. The page layout is unchanged around the sim, with no clipping or overflow. Figures 1–4 and the text were not touched, so I did not reopen them.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
