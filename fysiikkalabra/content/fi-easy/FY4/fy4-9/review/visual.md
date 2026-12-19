VERDICT: PASS
CONTENT-HASH: 7004eed89901aa34

## Blocking

## Polish
- [Minor] sim, "kosketus" capture (390 and 1280) — the red $\overline{F}$ label sits right above the cart and runs into the steel load block, so it is partly overlapped. The label was in the same place before the change, so nothing new. Fix: put the label to the left of the arrow tail, or raise it above the load block.
- [Minor] sim, "jousi" capture at 390 px — while the cart is nearly at rest, the $\overline{p}$ and $\overline{v}$ arrows shrink to a tiny head, so the symbols stand beside a mere dot. This is true to the physics (the vectors are near zero) and the same as before. No change needed.

## Checked
- Delta, simulation drawing only. The old and new states were compared at 390 px for kosketus (before and after) and at 1280 px for kosketus (after).
- The "after" captures I opened: jousi-390, kolme-390, kimmonnut-1280, alku-360. I did not open ennen-jousi, ennen-kolme, ennen-kimmonnut, jalkeen-kolme-1280, jalkeen-kimmonnut-390 or jalkeen-jousi-1280.
- Other captures: fy4-9-sim-1280 (the simulation card in the lesson) and fy4-9-top-390 (opening and hero).
- I did not open the other packet captures (the hero, kimpoaminen and the theory, example and exercise shots). The diff changes only the .webp files and sim.js of those figures, and the text did not move.
- The new look holds up:
  - The vectors with a white edge read clearly on the wall and bench. The heads are sharp and short vectors still show.
  - The graph card (white, rounded, soft edge) is clean. The glow and ring at the present point sit on the curve, do not hide it and do not touch the axis labels.
  - Colours are unchanged (force red, velocity blue, momentum purple), and the LaTeX labels, units and ticks are all in place.
  - No position or text moved. Nothing is clipped at 360, 390 or 1280 px.
  - The spring (steel coil) and the foam bumper both look right. The wheels, shadow and load block are tidy.
- Hash run at the start and at the end with `--lang fi-easy`: 7004eed89901aa34. (Without `--lang` the command gives the Finnish hash, f78b3e5aa077a8ee, which is not the one reviewed.)

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
