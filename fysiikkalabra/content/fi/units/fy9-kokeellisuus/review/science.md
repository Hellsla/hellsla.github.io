VERDICT: FAIL
CONTENT-HASH: 0063e769cb2de42a

Full review, round 3. I read the unit texts, inquiry.json, teacher.md and the Sovella set (s1–s10, solutions, answers.py, figures.py). I paid most attention to the round-2 fixes. Note that the packet's diff shows only unit.md and inquiry.json. The changes to tasks.json, solutions.md, answers.py and figures.py were read from `git diff 010c5da1a HEAD`.

## Blocking
- **A (assessment), s9 a rubric.** The criterion "Volttimittari on kytketty muuttuvan vastuksen rinnalle, ei sarjaan" was removed, and its point was moved to the series-circuit criterion (now 2 p). The part asks the student to mark *molempien mittarien paikat*. Under the rubric as it stands, a diagram with the voltmeter in series, or across the battery, still scores 3/3. Only the voltmeter's symbol is checked. This conflicts with the set's own *Yleisiä virheitä* ("a-kohdassa volttimittari piirretään sarjaan …"). The voltmeter's place is also the physics that c and d rest on: the ammeter sits between the battery and the voltmeter. Fix: give the point back to a voltmeter-placement criterion, or add "ja volttimittari muuttuvan vastuksen rinnalla" to the 2-point criterion. Make the same fix in en and fi-easy.

## Polish
- None new.

## Checked
I wrote one script that recomputes the numbers independently of answers.py:
- **Worked example, minute rises:** an open-cup Newton model with room and start temperature 20 °C, fitted to 18,9 K in 300 s, gives h = 0,731 W/K. The rises are 4,19 / 3,97 / 3,77 / 3,58 / 3,40 K, which sum to 18,91 K. The rest matches:
  - energy to the water 15,84 kJ, so 12 % is lost;
  - improved method (h/3, start 10 K below room): ΔT 21,4 K and c ≈ 4205 J/(kg·K).
- **Inquiry `lampotilan-nousu`:** ΔT_min = 10 K and t = 209,5 s ≈ 210 s. The new significant-figure reason (2,0 % has two figures) is sound.
- **s4 b:** 9,84 ± 3 % gives 9,54–10,14 m/s², which covers the accepted 9,6–10,1.
- **s9 b:** 2,3 ± 4,5 % gives 2,20–2,40 Ω, which covers the accepted 2,2–2,4.
- **s9 d:** "Tulos R = 2,3 Ω" now names the apparent resistance correctly. Recomputed: R_s 1,8 Ω, error 27,8 %, U(0,50 A) 3,62 V, E 4,52 V.
- **s10 a:** moving each of the four readings by ±0,5° the worst way gives n = 1,372–1,536, so ±0,082. The text's 1,37–1,54 and ±0,08 are correct, and n = 1,451.
- **s10 c:** ε = 2,40 % and 0,318 %, ratio 7,55. The new reason (the angles are given to two figures, and the 0,5° estimate is coarse) is acceptable.
- `practice.py check`: OK in all three languages, 140 points.
- **Unchanged content:** my round-2 checks still hold for everything outside the diff:
  - every choice has exactly one correct option;
  - the scope stays within FY1–FY8;
  - the measurement guardrails are followed;
  - the sisäenergia, lepokitka and lähtökitka wording is correct;
  - the crate force diagram is right (196 N, 40,0 N, 69,3 N, 156 N; no "liikevoima"; velocity is not drawn as a force).
- The unit hash was 0063e769cb2de42a at both the start and the end of the review. `reviews.py hash` has no lesson folder for a unit, so I used `units.py hash`.
