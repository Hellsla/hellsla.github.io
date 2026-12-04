VERDICT: PASS
CONTENT-HASH: 45521987d08eeb5b

## Blocking
None.

## Polish
- s3 e, hint 3: spelling slip "johonki" should be "johonkin".
- s9 a and s10 a/b still name the method (the $T = 2\pi\sqrt{L/g}$ model plus "jotta g saadaan kulmakertoimesta"; "(t, v)-kuvaajan kulmakerroin", "pinta-alana"). The intro says "Päätä itse, miten aineisto kannattaa esittää", so the two with the most naming are the most scaffolded. Acceptable at this review level; a level-3 version would ask only for g, a and s.
- Workload: Sovella is planned for 35–72 min (four multiple-choice tasks, four calculations, the 15 min Taitopolku and three new tasks). That is tight. The teacher plan already lets *Kolikkopino* and *Kuula kourussa* go home; make the same move for *Kirjoita koevastaus* if the class is slow.
- s1 c: the model answer could say that a shared start delay cancels when two runners are compared (links c to d). Carried from round 1, not blocking.
- Hints that give the full substitution (*Nopeus tangentista* hint 3, *Työ pinta-alasta* hint 3) are last-step hints behind a button and match the "Yritä ensin" order, so they are fine.

## Checked
- Hash `units.py hash fy9-mittaaminen --lang fi-easy` = 45521987d08eeb5b at start and end. Full mode, round 3; I judged the packet only (no captures).
- Ten original sovella tasks with invented, authentic contexts (source note says so): hand timing, paper, unknown liquid, kitchen scale, report critique, syringe and gas law, spring, falling ball, pendulum, braking. They differ in kind (calculation with uncertainty, graph building, linearisation, error types, critique, extrapolation, model validity). Each has 3–5 parts of rising demand; points per part 3–5; criteria use the shared keys and are specific. Titles name no model. Hints go question, method, first step.
- Changes since the passed version: the *Taitopolku* section follows the curriculum path table, calculated column, graph, analysis. Its model example (tangent v = 1,0 m/s, area 2,25 m) is cross-checked by the area and by the average velocity, so it teaches checking. The *pysähdy* check (12 N over 0,50 m gives 6,0 J) is a real retrieval check. The three new tasks step down in help (*Nopeus tangentista* names the tangent, *Työ pinta-alasta* names the area, *Kirjoita koevastaus* asks for the choice and the reading). The mistake values match real slips (150 in cm/s, 124,3 and 1,243 from dividing one point, 48 in N·cm, 0,54 and 0,72 for wrong areas). The answers 1,5 m/s and 0,48 J are correct. The figure map now shows a picture under each recognition cue and its aria-label carries the same data.
- inquiry.json `learn` and `contribution` match the new section. unit.json and teacher.md say 90 min, matching the plan (times add to 90).
- Finnish is clear and in the fi-easy register; numbers with units are in LaTeX.
- `docs/coverage/FY9.md` is not in the packet; I could not judge its gaps (gap, not a finding).
