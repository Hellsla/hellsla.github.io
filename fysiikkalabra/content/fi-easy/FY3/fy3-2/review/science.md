VERDICT: PASS
CONTENT-HASH: acc92e335497580a

## Blocking
None.

## Polish
- lessons/FY3/fy3-2/sim-spec.md:1 — "työ muuttuu lämmöksi" breaks the guardrail on heat — say that the work increases internal energy (not student text).

## Checked
- W = Fs is stated for a constant force along the motion; P = W/t and P = Fv keep their conditions. The scope stays inside FY3.
- Recomputed: 240 W and 180 J, and the mistake values 9.6, 0.24, 240 and 120. Areas under the (s, F) graph agree.
- Joule's experiment and the values 4.16 and 4.19 kJ/(kg·K) are consistent.
- Simulation run in Chromium with its own code and the plain Finnish strings, outside the built page (the page build was too slow to wait for); no script errors. 60 N, 10 m and 5 s give 600 J and 120 W, and the animation ends at t = 5 s with 600 J done.
- The pull button works from the keyboard (Enter).
- The hash was the same at the start and the end.
