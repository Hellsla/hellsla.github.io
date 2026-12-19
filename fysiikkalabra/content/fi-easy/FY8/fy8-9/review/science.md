VERDICT: PASS
CONTENT-HASH: 4f073a8bd2ebc8a4

## Blocking
(none)

## Polish
- inquiry.json simulaatio.calc — "jokainen ydin hajoaa … aikavälissä $\Delta t$ todennäköisyydellä $\lambda \Delta t$" is true only for a nucleus not yet decayed. Add "jos se ei ole vielä hajonnut" (borderline B; the model box says it correctly).
- assets/sims/fy8/fy8-9/sim.js:1069 — koe-2 and koe-3 lock $t$, but *Käynnistä* still runs the clock. Disable the button when `t` is locked, or tell the student not to start the clock.
- inquiry.json sovitus.solution (Järkevyys) — the net half-count 188 is compared with raw counts that include background. Compare with ≈ 193 instead; the result of about 70 s stays.
- lesson.md:250 — "suurempi kuin 1": at $t = 0$ the ratio is exactly 1, so write "vähintään 1".
- lessons/FY8/fy8-9/lesson-answers.py:926 — the comment says 0,17750; the value is 0,17754, as in the lesson.

## Checked
- Sim: my own mulberry32 with τ = −T½/ln 2·ln u reproduces koe 1 (1600/792/399/208), koe 2 (7, 12, 13, 7, 10) and koe 3 (0,489–0,509) as the feedback and model answer state them. `simState` gives N and frac, the experiments lock the right parameters, and the model box states the limits.
- Fits, my own least squares: Pa gives C = 0,010127 1/s, B = 5,54 and T½ = 68,45 s, so 68,4 s is right. The mistake values (71,8 s without B, 98,7 s for 1/C) are right, and 69,5 s lies outside the 1 % tolerance. Ba gives T½ = 151,9 s (−0,8 %). The figures' points match the data.
- Worked example: 97,6 MBq, between 137,5 and 68,75, three significant figures.
- Tc-99m: λ = 3,20·10⁻⁵ 1/s, about 32 decays per million per second. Etsi virhe: 4,33·10¹⁰ vs 6,24·10¹⁰, 31 % too small; one option is correct.
- tarkistus-3: ratio ≈ 43 900, ≈ 1459 half-lives in a year, 97,7 % of the Cs left. tarkistus-1: the memoryless answer ½ is right, and so is the distractors' feedback.
- Figures: kuvaaja is to scale. aktiivisuus: 720 → 360 kBq at 5 h. The pysähdy tasks and the exit ticket are right.
- Retrieval item: Mo-99 β⁻, Z 42→43. Definitions agree with the glossary; the content is within the FY8 scope.
- Hash 4f073a8bd2ebc8a4 at start and end.
