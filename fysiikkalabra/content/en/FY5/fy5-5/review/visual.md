VERDICT: PASS
CONTENT-HASH: 2dc7e2de42d5a44b

## Blocking

## Polish
- [Minor] simulation at 1280 px (`sim-1280`, `lab-1280`): the full-screen button still covers part of the "N" in the "200 µN" scale label. Move `yS1`/`yS2` about 14 px down in the `WIDE` layout.
- [Minor] simulation at 390 px, smallest forces, e.g. (10 t, 1 t, 10 m) and (1 t, 1 t, 2 m): the minimum arrows now point sideways, so the previous Blocking finding is fixed, but they are specks about 3 px on screen and the direction is hard to see without zooming. The minimum length belongs to the recorded decision B 911; if it is revisited, about 6 units would read better on a phone.

## Checked
- sim-390, sim-1280, lab-1280, exp-koe-1-390-1, exp-koe-2-390-1, example-390-2.
- Own canvas captures at 390 and 1280 px: (10,2,4), (10,1,10), (1,1,2), (10,10,9), (10,10,2), (1,10,2), with enlarged crops of the minimum arrows.
- Delta: the one fixed scale per colour (B 911, read on branch claude/b911-kirjaus) causes no clipping or label collisions; the longest arrows fit; the new m1/m2 label places are clear.
- The Reasonableness chain renders well; the "How to use" sentence (source diff) is clear English.

## Scores
illustrations 4 · typography 5 · Finnish 5 · accessibility 4
