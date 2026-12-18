VERDICT: PASS
CONTENT-HASH: 0a5de7e2a45b7e24

## Blocking
(none)

## Polish
- [Minor] sim, stacked 390 px layout, steel sinking (extra-...-teras-uppoaa-390, same before the change) — the labels $\overline{G}$ and $\overline{F}_\text{v}$ touch, and the label $\overline{v}$ sits in the force-diagram area, away from its arrow. This is the untouched force-diagram/label layout. Fix: offset the two labels horizontally, and keep $\overline{v}$ next to its arrow.
- [Minor] sim, Volume dropdown on the English page shows "1,0 dm³" (decimal comma) while the readout shows "1.00 dm³". It is a native option, unchanged by this diff. Fix: take the option text from the language file with a decimal point in English.
- [Minor] sim, sinking steel: the blue velocity arrow runs through the bench and out of the canvas. This is as before. If it is shortened, it should end inside the bench.

## Checked
- Extra after-change states at 1280 and 390 px: koivu-kelluu, teras-uppoaa, jaa-pidetty, teras-elohopea. Their before versions: teras-uppoaa 1280 and 390, teras-elohopea 1280.
- koko-360 (whole simulation on a 360 px phone).
- Standard captures: sim-1280, sim-t50-390, sim-t100-1280.
- Positions, labels and the force diagram are identical to before. The new look reads well: glass highlights, water light bands, mercury sheen, a tint over the submerged part, rod and open-headed arrow. Colour conventions are kept (force red, velocity blue). Contrast and legibility hold at 360 and 390 px. No clipping.
- The readout uses the decimal point on the English page (6.38 N, 0.653 dm³, 65.3 % V).
- Not opened: the contact sheets and the other captures (figures, theory, exercises, example). A diff limited to sim.js drawing does not touch them.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 4
