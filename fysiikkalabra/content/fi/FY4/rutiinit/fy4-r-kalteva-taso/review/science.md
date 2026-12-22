VERDICT: FAIL
CONTENT-HASH: 7b15bcc29938e6bf

## Blocking

1. **A.** Variant `komponentti`, small angles: a student who gives the whole weight gets the feedback for the wrong error. `templates/rutiini.js` shows the first error value within 2 %. For α up to about 11.4°, mg cos α (`kt-vaihdettu`) is within 2 % of mg (`kt-paino`), and `kt-vaihdettu` comes first. Example: row `#0000` (5.00 kg, 10.0°), answer 49.1 N: the page says "Käytit kosinia". This happens in 19 of the 300 rows. The order cannot fix it (the cosine error would then be called the whole weight). Fix: start α at 13.0° or more in contexts `kelkka` and `karry`.

## Polish

None.

## Checked

- Every hand-computed test (8) recomputed from my own formulas: all match.
- All 600 rows recomputed the same way: answer, sn and every error value agree. No error value lies within the 2 % answer tolerance (closest 6.4 %, `kn-paino` at 20.0°).
- Feedback matching simulated on every row with the page's 2 % rule: `tukivoima` has no wrong match, `komponentti` has the 19 above.
- Picture: angle α at the foot of the slope and between G and G_y; N perpendicular to the surface from the contact face, G straight down from the centre, components dashed. Measured lengths agree with 30°: G_x ≈ G/2, G_y ≈ 0.87 G, N ≈ G_y. No friction and no forward force, as the texts say. Alt text agrees.
- N = mg cos α is given with its reason (no acceleration perpendicular to the slope).
- Masses 1–50 kg and angles 10–40° are possible for a sledge, a cart and a box. fi, en and fi-easy agree.
