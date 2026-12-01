VERDICT: PASS
CONTENT-HASH: 3584078bb3837b3a

## Blocking

## Polish
- content/fi-easy/FY1/sovella/solutions.md fy1-s2 a) kohta 4 — "Ero 0,33 s voi olla kokonaan mittausvirhettä": with hand timing of about 0,1 s, the difference more likely comes from the push and the lowered ramp (kohta 1). Suggest "ilman epävarmuusarviota ei tiedetä, onko ero epävarmuutta suurempi".
- content/fi-easy/FY1/sovella/solutions.md fy1-s2 a) kohta 3 — the reaction time "0,1–0,2 s" is followed by the fix "ilmoitetaan sadasosasekunnin tarkkuudella". This is consistent only because the scatter (±0,08 s) is then stated. Suggest adding "ja ilmoitetaan epävarmuus" to the fix itself.

## Checked
- One script recomputes every number:
  - s1 floor fit: 0,7993 m/s, intercept −0,160 m;
  - s1 two points read off the line give 0,80 m/s, and 7,83 m at 10 s;
  - s2 means 2,37 / 2,40 s, half-ranges 0,08 / 0,07 s, difference 0,03 s, standard errors about 0,03 s.
  - All agree with answers.py.
- s1 data matches uniform acceleration on the ramp (a = 2,0 m/s², 0,80 m/s at the 16-cm end), which gives the −0,16 m intercept and the mechanism in d).
- s1 residuals are at most 1,9 mm, below the 2,5-mm pixel. A 3-mm uncertainty and 2–3 significant figures are justified. The extrapolation is 8 s, five times the 1,6-s interval.
- s2: solid balls of equal size roll in equal times whatever their mass, so the conclusion is physically right. The ramp acceleration of 0,43 m/s² is plausible.
- Guardrails:
  - the half-range is a cautious estimate, not the uncertainty of the mean;
  - overlapping results mean the difference "ei voida osoittaa";
  - the conclusion is limited to the conditions tested.
- Rubric: the criteria ask only what the task gives; the points add up (12, 15, 14); other valid methods are accepted.
- Scope stays within FY1. The data is marked as example data with a source note.
- The physics and numbers are the same as in the fi version; the Selkeä suomi rewording changes no claim.
- The hash was 3584078bb3837b3a at the start and at the end.
