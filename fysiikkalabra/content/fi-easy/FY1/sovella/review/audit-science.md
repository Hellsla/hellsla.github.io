VERDICT: FAIL
CONTENT-HASH: ba50dc23ba762251

## Blocking
1. **B, missing condition** (solutions.md, fy1-s2, Hyväksytään myös, bullet 1): "esimerkiksi keskiarvon keskivirheellä. Päätelmä on sama: ero on epävarmuutta pienempi." The standard errors of the means are 0,031 s (steel) and 0,025 s (plastic), so the difference 0,03 s is larger than the plastic ball's. The claim holds only against the uncertainty of the difference (0,040 s), which is not stated. It also disagrees with part b, which correctly says the difference is not clearly larger than about 0,03 s. A student who uses the accepted method gets numbers that contradict the text. Fix: "Päätelmä on sama: ero ei ole selvästi epävarmuutta suurempi."

## Polish
- None.

## Checked
- Whole packet read: lines 1–350 and 346–508 (last line). `docs/physics-guardrails.md` read in full.
- All numbers recomputed from the task data with my own script. s1: read slope 0,80 m/s; fits 0,800 (t ≥ 0,4 s) and 0,799 m/s (t ≥ 0,6 s); constant term −0,16 m; largest deviation 1,9 mm; 7,8 m at 10 s; a line through all points gives 0,756 m/s, so "liian pieni" is right. Ramp data fit constant acceleration to 0,16 m at 0,4 s. s2: means 2,37 and 2,40 s, half ranges 0,08 and 0,07 s, difference 0,03 s. All agree with solutions, rubrics and answers.py.
- s2 ball masses fit equal-sized solid steel and plastic balls. The six listed flaws are real and each correction removes its flaw. Half the range is correctly called a cautious estimate, not the uncertainty of the mean.
- Points: s1 3+3+3+3; s2 8+4+3; s3 14. Rubrics match the tasks and solutions.
- Scope: FY1 only; rolling resistance is only named. Invented data are marked as examples.
- Figure: judged from the figures.py code, not from a rendered image.
- Hash the same at the start and the end.
