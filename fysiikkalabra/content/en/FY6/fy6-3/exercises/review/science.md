VERDICT: PASS
CONTENT-HASH: 6f467f93da5bb300

## Blocking
None.

## Polish
None.

## Checked
- Delta, round 1: the packet's diff judged in the context of its task (L3-05); unchanged solutions were not read again.
- L3-05: R20 = 2.000 Ω, R80 = 2.762 Ω, increase 38.1 %; the resistances differ by 38 %, so the removed "almost equal" was wrong.
- The new reason holds: the uncertainty of a difference is a larger share of the difference (0.762 Ω) than of a single resistance, so two figures is a justified choice.
- L3-05 answer 38 %, tolerance and unit agree with answers.py and the Finnish set; numeric answers and tolerances of the whole set equal the Finnish ones (script comparison).
- The Finnish solution gives the same reason.
- Hash the same at the start and the end.
