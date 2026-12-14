VERDICT: PASS
CONTENT-HASH: d624d6f9e577e891

## Blocking

## Polish
- lesson.md:172 (`ydin`, the *uppoaa* column; figures.py:121): the moving aluminium cube has a long v arrow, but only G and F_noste are drawn and the caption gives no condition. Line 299 and the *nousee* caption state the release-moment condition, so this is not an error. Shorten v, or add "heti vapautuksen jälkeen" (carried over from round 1).
- lesson.md:150 (hero iceberg): 78 % of the drawn area is below the surface, but the exit ticket says about 90 %. If the proportion matters, draw about 90 % below (carried over).

## Checked
- The diff (lesson.md:292, *Yleinen virhekäsitys*, fourth misconception): the new condition is that the body is at rest and no other force (lanka, tanko, pohja) acts on it. That condition is correct, and it is more exact than the old "levossa nesteessä": a body at rest on a string or on the bottom has $F_\text{noste} \ne G$.
- It is now consistent with line 193 ($T + F_\text{noste} = G$ for a body at rest on a string), line 153 (floating at rest gives $F_\text{noste} = G$), summary line 297, the `ydin` figure's *kelluu* label, and the check-3 model answer and criterion ($T = G - F_\text{noste}$).
- A neutrally buoyant body moving through the liquid also has $F_\text{noste} = G$. Leaving that case out of "vain, kun" is a fair simplification at this level (C), not a finding.
- No number, symbol, figure, simulation or inquiry item changed, so the round-1 recomputation still holds.
- `reviews.py hash fy4-17` was run at the start and at the end and gave the same result: d624d6f9e577e891.
