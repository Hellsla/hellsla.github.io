VERDICT: PASS
CONTENT-HASH: 287297a41a88066c

## Blocking
None.

## Polish
- s2 b, answer: the reason for two significant figures now names only the fuel mass, but 3.5 kg is computed from the thermal power; the fuel mass enters only the 83 %. The rounding itself is fine, since the power is given as about 2000 W — optionally give that as the reason.
- s3 c (carried): the "asked" line names the more uncertain point and leaves out the other cause of uncertainty.
- s3 b tick 4 detail (carried): omits the ratio of two distant points, which the tick accepts.
- fy8-s3-gm alt text (carried): names a tape measure, but the figure draws dimension lines.

## Checked
- Delta review: only the lines changed since 888c466401bf04cb, and the tasks and criteria they touch. The rest rests on the earlier report.
- s1 b: the added condition is right: at ordinary intensities an electron takes energy from one photon at a time (two 1500 nm photons would have 1.65 eV, but such absorption needs very high intensity). The claim stays false; the criteria agree. Recomputed: limit 1107 nm, 1500 nm photon 0.83 eV.
- s2 b recomputed: 3.52 kg and 83.3 %.
- s3 d: the inverse-square law of the dose rate now states both conditions, a point source and little attenuation in air; true for caesium-137 gamma radiation over tens of centimetres. The formula and the numbers are unchanged.
- practice.py check: OK (84 points). Hash the same at the start and the end.
