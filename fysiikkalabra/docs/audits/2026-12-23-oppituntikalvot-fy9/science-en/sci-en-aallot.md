# Science review: content/en/units/fy9-aallot/kalvot.json (English)

VERDICT: CHANGES NEEDED (1 should-fix on a slide, 1 error in a figure's alt text; the rest is polish)

## Recomputed
- T = 2π√(0.40/25) = 0.7948 s -> 0.79 s; v = 0.060·√(25/0.40) = 0.4743 m/s -> 0.47 m/s. Both render correctly.
- 3.0 kHz: air 340/3000 = 0.113 m -> 0.11 m, 8.82 waves per metre (drawn 8.82); water 1500/3000 = 0.50 m, 2 waves (drawn 2).
- 10 lg 2 = 3.01 dB. Doubled f at constant v gives λ/2 (option B is drawn with 4 waves against 2; A and C are wrong).
- Standing waves, interference conditions, Doppler signs, echo d = vt/2: correct. Decimal points and units: correct.

## Simulation (fy5-13)
Title and notes match: the menu offers string / open tube / tube closed at one end, frequency, L and v; nodes N and antinodes A are marked and counted.

## Findings (severity, slide id, current text -> proposed text)
1. SHOULD FIX (B), `aani`: `A changing distance changes the pitch heard.` -> `When the distance changes, $f \\neq f_0$.`
   The shortened text can be read as "the pitch keeps changing as the source gets nearer", a common Doppler misconception. The Finnish says that the heard frequency differs from the source's frequency.
2. SHOULD FIX (A, alt text only), `seisova`, kalvot_figures.json: `S is a node and K an antinode.` -> `N is a node and A an antinode.`
   The English figure shows N and A.
3. Polish, `putki`, kalvot_figures.json: `air sounds, not water` -> `the air column sounds`
   The current label is true but reads ambiguously, and it drops "column", which is what L measures.
4. Polish, `tunnista`, kalvot_figures.json: `wave speed, frequency, length` -> `speed, frequency, wavelength`
   "length" alone is not λ.
5. Polish, `virhe-taajuus`: `the frequency stays because the source sets it.` -> `the frequency stays the same because the source sets it.`

## Noted, no change proposed
- The deck uses 340 m/s and 0.11 m; the unit page uses 350 m/s (warm hall) and 0.12 m for the same whistle. The Finnish deck does the same, and guardrail P9 allows small differences.
- Alt texts say "pipe" and "string" where the slides say "tube" and "rope".
- The proposed replacements were not rendered; check the fit of 1, 3, 4 and 5.
