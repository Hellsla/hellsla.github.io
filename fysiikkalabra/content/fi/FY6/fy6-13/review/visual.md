VERDICT: PASS
CONTENT-HASH: 8f1ae415e2c492ed

## Blocking

## Polish
- [Minor] example stage 5, `6750 W` has no thin-space grouping; stage 6 states the rounding (6,8 kW), so it is harmless.

## Checked
- Delta round 1. Opened example-390-2 (stages 6-7): the Järkevyys line "Jos kondensaattoriin siirtyy noin 2 W" renders cleanly, with LaTeX units and decimal comma, and the chain 6,75 J : 2 W ≈ 3,4 s is unchanged; no clipping.
- Opened theory-1280-1: the changed Lataus ja purkautuminen paragraph ("käytännössä valmis … lähes yhtä suuri … ei enää juuri kulje") reads fluently, with U_C and U_0 as inline maths; the figures beside it are unchanged and the layout is intact.
- Opened stage-ennusta-390-1: the inquiry.json edit (E to W in the feedback) touches only the feedback texts, which this capture does not open; the source diff shows consistent W = Pt with LaTeX units.

## Scores
illustrations 5 · typography 5 · Finnish 5 · accessibility 5
