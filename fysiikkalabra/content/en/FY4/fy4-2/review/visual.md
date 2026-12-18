VERDICT: PASS
CONTENT-HASH: a52fb290348bd74c

## Blocking
(none)

## Polish
- [Minor] sim canvas, 390 px — at about t = 2 s the ghost carts, the live cart and the two arrows crowd the left end of the road, so the lower arrow label sits close to the cart roof. It stays readable; no change needed unless the layout is revisited.
- [Minor] process — the packet named hash a52fb290348bd74c, but the hash at review time was a93411d4035748e5 (the only working-tree change is review/checks.txt). I judged the captures as they were; the developer should confirm they were made from the current sim.js.

## Checked
- sim-390 (start) and sim-t25-390 and sim-t50-390 (mid-run, with the ghost carts and the speed streaks), the road, cart, clouds, hills, arrows and graph cards.
- sim-1280 (start) and sim-t100-1280 (end of run): the graphs, the filled v-area, the cart at x = 36 m.
- docs/audits/2026-12-18-sim-grafiikka-fy4a/fy4-2-en-390.png (fi and en side by side). Readout and slider labels in English use a decimal point: "2.0 m/s²", "0.0 m", "t = 3.4 s", all as KaTeX with upright units and a thin space. The Finnish side keeps the comma.
- Colours kept: velocity blue, acceleration orange. The arrow heads are sharp and the arrows read clearly. Label positions and text are unchanged. There is no clipping or overflow in the captures.
- Not opened: the figure captures and the exercises, because only the sim drawing and figures.json changed. The earlier PASS covers them.

## Scores
illustrations 4 · typography 5 · Finnish 4 · accessibility 4
