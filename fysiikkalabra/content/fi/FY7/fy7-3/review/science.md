VERDICT: PASS
CONTENT-HASH: 8f11bc1aed2e030c

## Blocking

## Polish
- lessons/FY7/fy7-3/figures.py:341 (opt-axis-half, the correct option of Ennuste 2) — the curve 1 − 0,5x² already falls to 0,875 halfway to the end; the model coil (R/l ≈ 0,10, end/centre 1,25/2,46 = 0,51) gives 0,98 there and 0,90 at three quarters, so the field is nearly flat and drops near the end, as the feedback says ("lähes homogeeninen keskiosassa"). Not wrong for the option's claim (the end value), but the picture of the right answer hides the uniform interior — draw the finite-solenoid profile (or flat then a drop) for the four end values, and drop "tasaisesti" from its alt text.

## Checked
- Delta review, round 1: `"layout": "figures"` and figure keys on Ennuste 2 (pred-2) and Tarkistus 1 (inquiry.json:395); texts, correct flags and feedback unchanged.
- Ennuste 2 keys flat/half/zero/up match end values 1; 0,5; ≈0; 1,4 (captures fig-2…fig-5).
- Recomputed finite solenoid: end/centre = √(l²/4+R²)/√(l²+R²) = 0,51 for R/l = 0,104; the correct option "noin puolet" stands.
- Tarkistus 1: current up through the table = out of the page from above; right-hand rule gives counter-clockwise field. Captures fig-14…fig-17: same (all north), out (radial), ccw (E→N, N→W, W→S, S→E), cw; the ccw figure is keyed to the correct option, the cw one to the distractor whose feedback names reversed current.
- Needle convention (pointed red half = N) consistent with fy7-1's option figures.
- Last commit to figures.py only moved the "pohjoinen" label; physics in the captures unchanged.
- Content hash 8f11bc1aed2e030c at start and end.

## Vanhan sisällön löydökset
Ei löydöksiä.
