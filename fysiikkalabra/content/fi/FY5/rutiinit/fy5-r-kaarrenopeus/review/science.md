VERDICT: PASS
CONTENT-HASH: d7091dedc6efe735

## Blocking
None.

## Polish
- $g=9{,}81\,\text{m/s}^2$ is listed under "Annettu", but the situation never gives it (all three languages). Not blocking: it is a table constant, and the passed templates (nyppyla, tukivoimat, jaksonaika) do the same. Naming it in the situation would make "given" true.

## Checked
- Own code: 8 hand tests, 600 rows, 1200 error values; no deviation. Error values are at least 68 % from the answer.
- `ilman-juurta`, `ilman-juurta-kmh`, `ilman-g` and `ei-muunnosta` compute what their feedback says, in all three languages.
- Model: horizontal road stated, N = mg, fully developed static friction gives the normal acceleration at the greatest speed; the mass cancels. Conditions are stated.
- The km/h variant asks for the unit and converts by 3.6.
- Picture: r runs from the centre to the middle of the lane.
