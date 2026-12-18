VERDICT: PASS
CONTENT-HASH: cc9767f41f9e549c

## Blocking

## Polish
- assets/sims/fy4/fy4-17/sim.js:1324 — in mercury the submerged part of the cube shows through a semi-transparent grey tint, so mercury looks see-through. This is a drawing convention and does not mislead about the forces — optionally make the mercury tint almost opaque, or keep the outline only.
- content/fi-easy/FY4/fy4-17/lesson.md:290 — "Kappale, joka on kevyempi kuin neste, nousee" sits right next to the misconception box, which warns against "kevyt kelluu" — say "jonka tiheys on pienempi kuin nesteen" (C, wording only).
- content/fi-easy/FY4/fy4-17/inquiry.json:865 (exp-4, correct option) — "kun kuutio on vain osittain veden alla" refers to mercury — "osittain elohopean pinnan alla".
- assets/sims/fy4/fy4-17/sim.js:1260 — before release the readout shows "levossa" with ΣF ≠ 0 and only G in the diagram. That is right for the instant of release (v = 0, a ≠ 0), but a student may read it as equilibrium. Optional: a state word such as "vapautushetki".

## Checked
- The diff since origin/main changes only drawing (wall, bench, liquid shading, tint, cube shading, rod, open-headed velocity arrow). update/buoy/advance/settle, simState and the force diagram are unchanged. The tint area ends at the surface and at the tank bottom (H = 0,32 m matches surf→bot at both layouts).
- One script recomputed every number of the lesson, inquiry and exit ticket with my own formulas (G 4,41/6,38/9,00/26,5/76,5 N, F_noste 9,81 and 133 N, F_p ±, 45,0/91,7/57,6/89,9 %, exp-3 4,91 N, example 0,640 and 6,40 cm, siirto 288 kg and 2943 N, check-2 0,320 dm³, check-3 2,65/0,981/1,67 N, person 0,886 N). All agree with lesson-answers.py and the texts.
- A replica of the sim's ODE was run for all 135 settings (3 liquids × 5 materials × 3 volumes × 3 start depths). Every run settles (floating or on the bottom) before 8 s. In mercury a wooden cube hops at most 4 mm out of the liquid while settling, which is covered by the "vain havainnollistus" statement.
- Experiments: exp-1 at 15 cm is fully submerged and gives Fn and Fp. exp-2/4 give FnS/VsS/fracS/NS only once settled. exp-3 depths 0–20 cm isolate the depth. Each experiment's locked variables isolate the one it varies.
- Predictions, checks and distractors: exactly one correct option in each, and every distractor's feedback gives the right physics.
- The figures ydin, kaava, esimerkki, esimerkki-tulos and check-a…d are to scale (Al 0,37 G; wood 600 → 1,67 G and 60 %; 64 %). Each check-b/c/d carries exactly the one error its feedback names. malli-lanka is drawn with fbd.py from m = 0,270 kg.
- Force diagrams follow the checklist: rectangle body, G from the centre, F_noste/N pushing from below, rod and thread forces from the top face, velocity in blue off the body.
- The model's limits are stated in the sim boxes (wide tank, linear drag, no added mass, no air buoyancy). Archimedes' law, the floating condition and buoyancy in air are within the scope note (B 321).
- The worked example and the siirto/check-2 solutions are symbolic first and have all seven stages.
- The hash was the same at the start and at the end.
