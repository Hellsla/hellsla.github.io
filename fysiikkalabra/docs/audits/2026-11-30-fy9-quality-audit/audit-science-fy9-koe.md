VERDICT: PASS
CONTENT-HASH: 4ee92e3c158fc60b

Mode: audit (full). Unit hash `python3 scripts/units.py hash fy9-koe` was 4ee92e3c158fc60b at the start and at the end.

## Critical
None.

## Major
None.

## Minor
1. **Sovella fy9-koe-s3 c: the reason given for the precision (B, unstated condition).**
   - The task says "Kuuden tunnin kuluttua, kello 13.00". That is a time span the task sets, so by the house rule it is exact and does not limit the precision.
   - The solution still writes "kaksi merkitsevää numeroa kuten massassa 0,50 kg ja ajassa 6,0 h". The rubric detail has "t = 6,0 · 3600 s", and Hyväksytään myös says "massa ja aika tunnetaan kahden numeron tarkkuudella".
   - The answer is unchanged: P = 4190 · 0,50 · 15,0 / 21 600 = 1,455 W ≈ 1,5 W.
   - Fix: give the mass 0,50 kg as the only reason for two figures, and write t = 6 · 3600 s.
2. **Sovella fy9-koe-s4 c, energy meter.** The remedy "suurempi lämpötilan nousu tai toistot, joiden keskiarvo lasketaan" is offered against the 0,001 kWh resolution (1,85 % of 0,054 kWh). A larger heating energy does reduce it. Repeats do not reduce a resolution limit when the readings repeat: the guardrail says repeating reduces random error. Fix: "suurempi energia (suurempi lämpötilan nousu tai vesimäärä)", and drop "toistot" from this item.
3. **Kertaustesti testi-16 "pöytälampun".** A desk lamp is normally on mains power. A task that has a student put a multimeter in series to measure its current suggests an unsafe practice; FY6 has its own safety chapter. Fix: "paristokäyttöisen pienoislampun", or a lamp in a low-voltage circuit.
4. **Sovella fy9-koe-s2 b, rubric.** The criterion gives the 2 transfer points only for L and T². Hyväksytään myös accepts the swapped axes but not (√L, T). The matching task in fy9-aallot (s3) does accept (√l, T). The task asks only for "kuvaaja, jonka pisteet asettuvat suoralle", so (√L, T) is a correct answer. Fix: add it to Hyväksytään myös with slope 2π/√g, or say in the task that the line should test T² ∝ l.
5. **Point totals.** The parts add up to 15, 16, 14 and 16 points. The same page teaches that Osa II tasks are 15 p and Osa III tasks 20 p, and the intro presents these tasks as "kokeen tehtävätyypit". This is a small inconsistency of format, not of physics. Fix: 15/15/15/15, or a sentence saying that the totals are not exam totals.

## Blocking
None.

## Checked
- I recomputed every number in one script (`scratchpad/calc/koe.py`), working from the task data with my own formulas. All of these agree with the files to within rounding:
  - bath 17 011 400 J = 4,725 kWh, 2,36 h at 2 kW
  - graph slope 0,62 m/s; time budget 360 min
  - scooter 71,1 N (B's 7,1 N would give 0,11 m/s²); shower 5,0 MJ
  - ρ 2700 kg/m³ (distractors 2,7, 2,7·10⁶ and 0,37); 0,60 kW; 26,25 MJ ≈ 7,3 kWh; 458,8 kJ (534,2 and 2251)
  - tyre 277,4 kPa (357,7 and −236,25); 7,8125 m/s² and 3,2 s; 8,929 m/s (KE distractor 11,57)
  - 0,7795 m; 28,90° (58,75); 0,30 N ≈ 30,6 g weight; Hα 656,5 nm (91,2 and 364,7); 0,444 m/s²
  - Sovella s1: 36 198,9 J, 134,07 W, 214,07 W, 262,7 kJ, 11,9 % and about 8 climbs, 321 kJ at 18 %
  - Sovella s2 fit: k 4,026 s²/m, b 0,0620 s², g 9,807 m/s²; the line passes (0,100; 0,464) and (0,900; 3,685); g from the read points 9,808 m/s²; L-intercept −1,54 cm; g from the first point alone 9,07 m/s²; reading error ±0,30 m/s²
  - s3: 1,455 W, about 52 W in an open mug; s4: 86,2 %, 97 s
- **Physics.** Every claim matches the guardrails: the melting wording; LED energy becomes internal energy; net transfer; the third law; normal acceleration; the photon threshold; ideal-gas conditions; Q = cm∆T without a change of state.
- **Choice tasks:** each has exactly one correct option, and every distractor's feedback is right. The Tutki rubric (A 1 p, B 4 p) is consistent with its own pisteytysohje.

## Scores
1 Physics and mathematical correctness: 4
2 Conceptual clarity:
3 Pedagogical effectiveness:
4 Exercise quality and variety:
5 YO examination readiness:
6 Experimental reasoning and data analysis (physics: models and uncertainty): 4
7 Illustration and diagram quality:
8 Mathematical typography:
9 Finnish editorial quality:
10 Accessibility and responsive usability:
