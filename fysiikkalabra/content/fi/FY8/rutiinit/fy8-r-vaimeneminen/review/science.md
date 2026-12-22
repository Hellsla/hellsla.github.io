VERDICT: PASS
CONTENT-HASH: ab2d1d580789f0e5

## Blocking

None.

## Polish

None.

## Checked

- 8 hand tests recomputed with my own code (Decimal, half-up): all match.
- All 600 rows recomputed: every answer, sn and error value matches. Smallest gap between an error value and the answer: 5.0 % (`taa-jako`).
- The per cent is handled correctly although the answer formula uses the converted p (ln(1/p)) and the error formulas the raw number (100/p).
- Error models: division by 2d/d½; base e without ln 2; linear loss at the rate of the first half-value layer; missing division by ln 2. Each feedback describes what produces the value.
- Pictures (fi and en), measured in pixels on the fi one: 399 at 12 mm, 200 at 24, 100 at 36, 59 at 45. I0 = 800 and d½ = 12 mm sit on grid points. No answer or half-value thickness is marked. The alt texts agree.
- Net count rate (background subtracted) proportional to intensity: stated, and as in chapter fy8-12. The material is unknown, so no table value is contradicted.
- Reasonableness holds in every row: I < 400 per minute, d > 12 mm. Thicknesses over 48 mm lie outside the graph, but the solution does not ask for a check there.
- fi, en and fi-easy have the same physics. `rutiini.py check` ok for this template; `physics_phrases.py`: 0 sentences.
