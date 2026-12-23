VERDICT: PASS
CONTENT-HASH: 7248548b6b58e500

## Blocking
None.

## Polish
- `heiluri`: the situation gives the "langan pituus", while the chapter defines l as the distance from the support to the bob's centre of mass. "Heilurin pituus" would match it. The difference is small for these lengths.

## Checked
- Own code: 8 of 8 hand tests agree; all 600 rows and every error value agree.
- `nurin`, `ilman-juurta` and `ilman-kaksipii` match their feedback in both variants. Near l = g the wrong forms approach the right one; the generator drops those rows, and the closest left (l = 8.86 m) is 5.0 % off, outside the 2 % tolerance.
- The small-angle condition is stated; independence of amplitude (spring) and mass (pendulum) is right.
- g is not in the pendulum's situation, as in the chapter's own tasks (standard value); accepted.
- Units, three significant figures, the 1 m pendulum's 2 s, and both figures are right.
