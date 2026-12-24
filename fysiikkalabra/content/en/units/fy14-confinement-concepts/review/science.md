VERDICT: PASS
CONTENT-HASH: a932843e755483a5

## Blocking
None.

## Polish
1. (carried over) inquiry.json line 192: "superconductor at about 20 K" can read as a critical temperature. "superconductor used at about 20 K" is exact.
2. (carried over) figures.py, aspect() docstring says "the same plasma minor radius a", but the two drawings use different sizes.
3. unit.md line 38, icf aria-label: the X-rays are "drawn as straight orange lines"; the picture now has arrows from the wall side towards the capsule. Say "orange arrows pointing at the capsule".
4. icf figure, panel 2: the top and bottom X-ray arrows start in line with the open laser holes, though X-rays come from the walls. The slanted and side arrows show it correctly.

## Checked
Delta review of commit 17749dc609, not a full review: only the changed places and the paragraph, question or figure around them were judged.

- Pinch figure viewed: Z-pinch, current right, field out of the page above and into it below, force inward on both sides; theta-pinch, front of the coil current downward, field right. Both agree with the right-hand rule. The moved field label stands beside a field symbol.
- ICF picture compared with the old one: laser arrows go in through the ends to the inner wall, X-ray arrows go to the capsule, implosion arrows inward. Right for indirect drive.
- Recomputed: 3.15 : 2.05 = 1.54. The added meaning of ignition agrees with the misconception section (G > 1).
- check-3: exactly one established result; the SPARC option is a prediction and no longer dates the gain to 2027; the new grid option is false and its feedback right.
