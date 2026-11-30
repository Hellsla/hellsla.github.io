VERDICT: PASS
CONTENT-HASH: ec8da88d3fa0d031

Mode: audit (full). Unit hash `python3 scripts/units.py hash fy9-aallot` was ec8da88d3fa0d031 at the start and at the end. (`practice.py hash` gives the empty-string hash for a unit, so the unit hash is the one recorded here.)

## Critical
None.

## Major
None.

## Minor
1. **inquiry.json `jousitus`, solution, Järkevyys.** The text says "kori heilahtaa ylös ja alas vähän yli kerran sekunnissa". My recomputation: k = 90 · 9,81 / 0,0080 = 110 363 N/m and f = (1/2π)·√(k/1290 kg) = 1,472 Hz, which is about 1,5 oscillations per second, not "a little over once". The answer, T ≈ 0,68 s, is right; only this check sentence is loose. Fix: "noin puolitoista kertaa sekunnissa".

## Blocking
None.

## Checked
- I recomputed every number in one script (`scratchpad/calc/aallot.py`), working from the task data with my own formulas. All of these agree with tasks.json, solutions.md, inquiry.json and answers.py to within rounding:
  - the hook: λ 0,117 m and 0,50 m
  - pipe B: v 342,6 m/s; pipe A: 342,8 m/s
  - jousitus 1,472 Hz and its distractors 0,679, 5,573 and 9,249
  - poiju 1,722 m/s
  - juna 27,46 m/s, with f₀ 517 Hz and the distractors 50,82, 54,92 (= 2v_L) and 98,86
  - konsertti 178,3 m, distractors 1589 and 24,47
  - P–S wave distance 119,3 km
  - s1: 142,6 m/s, 3,118 m, 577,2 mm, 70,8 mm and 108,5 Hz; the 2nd fret on a 648 mm scale is at 70,7 mm
  - s2: 11,33 mm, 2,04 m, 30,54 and 31,08 kHz
  - s3 least-squares fit: k 4,040 s²/m, b 0,0546 s², g 9,77 m/s²; the line passes (0,10; 0,459) and (0,90; 3,691); the l-intercept is −1,35 cm; l(2,00 s) is 0,976 m; a fit forced through the origin gives g 9,58 m/s²; the 5° correction is 0,05 %
  - s4: 100 dB at 40 m, 80 dB at 400 m, 15 min allowed exposure
  - s5: 354,2 ± 51,6 m/s, range 309–415 m/s; the 334 m/s estimate at 5 °C agrees with 331,3 + 0,606·T
  - s6: 18,79 m/s, x 21,59 m, depth 39,59 m, a 26,17 m/s² (2,7g), T 4,867 s, distractor 14,6 m
  - s7: 6,5 m, Δs 0,50 m, λ 1,001 m, 686,8 Hz
  - s8: 0,600 m, 30 m/s, 37,5 Hz, 12,5 and 25 Hz
  - teacher's Moon pendulum 0,164 m
  - total points 5·15 + 12 + 13 + 20 = 120
- **Figures.** "pilli" is to scale (47 px = 0,1175 m, 200 px = 0,50 m on a 400 px = 1 m bar). I checked the catalog descriptions of fy5-10/yt-kuvaaja (T = 0,40 s), fy5-12/ruudukko-tehtava (12 and 5 squares of 0,50 m) and fy5-13/kuvio-tehtava (1,20 m, four loops) against the task data. The s3 graph data match answers.py.
- **Model conditions** are stated where each model is used: small angles, Hooke's limit, in-phase sources, one moving body in Doppler, a point source with no reflections, a still medium. The measurement terms follow the guardrails: half the range is "karkea arvio hajonnasta" and overlapping intervals mean "ei pysty erottamaan".
- **Choice tasks:** each has exactly one correct option, and every distractor's feedback is right. Every rubric criterion asks only for what its task gives. Hyväksytään myös accepts the alternative methods.

## Scores
1 Physics and mathematical correctness: 4
2 Conceptual clarity:
3 Pedagogical effectiveness:
4 Exercise quality and variety:
5 YO examination readiness:
6 Experimental reasoning and data analysis (physics: models and uncertainty): 5
7 Illustration and diagram quality:
8 Mathematical typography:
9 Finnish editorial quality:
10 Accessibility and responsive usability:
