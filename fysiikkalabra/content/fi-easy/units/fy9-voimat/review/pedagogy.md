VERDICT: PASS
CONTENT-HASH: 1d0786386b67f3ca

Delta review of the changes on claude/fy9-vastausrajat against origin/main (d92d32ba7), fi-easy fy9-voimat: Sovella s1 c (limit angle rounded up to 20 degrees) and s7 c tolerance; the rest not re-judged.

## Blocking
None.

## Polish
None.

## Checked
- s1 c: the question asks for the smallest angle, the hint now prompts the rounding direction, rubric and model answer give 19,3 degrees rounded up to 20 degrees; the field accepts 19,3 and 20, not 19. Wording in all three languages is clear (diff).
- s7 c: tolerance 0.02 accepts 48 and 48,4 m/s and rejects the graph's last point 47,3 m/s named in the common mistakes.
- Captures: part of s1 at 360 px (fi, rubric); the others not opened.
