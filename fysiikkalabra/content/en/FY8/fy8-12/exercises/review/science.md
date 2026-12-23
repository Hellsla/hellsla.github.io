VERDICT: PASS
CONTENT-HASH: 2d57f50aec3a6e26

## Blocking

## Polish
- solutions.md:303 — this Level 1 solution uses sqrt(N) as the random variation of a count without saying so; the rule is first stated in the text of a Level 2 task — say once that the variation of a count N is about sqrt(N) (teacher-approved text, so only with the teacher).

## Checked
- Hash 2d57f50aec3a6e26 at the start and the end. Only the diff since the passed version was judged.
- L1-07 recomputed: 1215 / 0.75 min - 90 = 1530 per minute. sqrt(1215) = 34.9 pulses, divided by 0.75 min = 46.5, so "about 35" and "about 50 per minute" are right.
- A variation of about 50 per minute shows in the third figure (the tens) of 1530, so no more than three figures is justified; the old reason (90 has two figures) is gone.
- Tolerance 0.02 accepts 1499-1561 per minute, so 1530 and 1500 pass; 1620 (background not subtracted) and 1125 (background and time not converted) do not.
- L2/L3 graph tasks: only the decimal sign changed; 800 x 0.5^2.5 = 141.4 and 12 mm x ln 50 / ln 2 = 67.7 mm still hold.
