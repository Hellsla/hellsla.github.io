VERDICT: PASS
CONTENT-HASH: 32211944e22a42fd

Scope: full audit from the packet text (unit.md, inquiry.json, teacher.md, nine Sovella tasks with solutions). Captures not opened; layout, figures and phone fit not judged here. I recomputed the task answers and found no numerical error.

## Blocking / Critical
None.

## Major
1. **Target:** unit.md, "Gravitation and satellites", paragraph after the `kaavat` block.
   **Evidence:** "The gravitational field strength $g$ ($\text{N/kg}$, that is $\text{m/s}^2$)".
   **Problem:** the house rule is g always in m/s², never N/kg. The unit is also introduced as a gloss, so the student meets two units for the same quantity in the one place the lesson defines g.
   **Fix:** "$g$ ($\text{m/s}^2$)" and keep the idea "force per unit mass" in words.

## Minor
1. **Target:** inquiry.json, stage `ennusta` (lt-1…lt-6) and `tutki` (aineisto).
   **Evidence:** the six items are retrieval checks. The aineisto says "First think about why the curve falls…" with no commitment step.
   **Problem:** no prediction is committed before the evidence. The hook question "What decides how far from the Earth it must orbit?" is never answered by the investigation. The task only turns r and v into T.
   **Fix:** before the numeric question, add one committed choice such as "Will the GPS period be about 2 h, 12 h or 24 h?". Or ask the hook question again over the same curve.
2. **Target:** teacher.md lesson plan, 35–55 min.
   **Evidence:** "four multiple-choice questions in pairs (about 6 min), then four calculations alone", all in 20 minutes.
   **Problem:** about 3.5 min per calculation. *A snow shovel held level* needs two moments and two unit steps. The plan itself has the slower group do only two of the four.
   **Fix:** state two calculations as the in-class target and the other two as homework.
3. **Target:** repetition across the unit.
   **Evidence:** weightlessness is asked in lt-6, satelliitin-voimat, s4a, s7c and tarkistus-3's neighbour. The `v = sqrt(μ₀ g r)` chain appears in puhelin and s8c. The `r = R + h` period chain appears in tiedesatelliitti and s2a. Moment equilibrium appears in 5 tasks (s1, s9, s5, lumilapio, tarkistus-2).
   **Fix:** swap one weightlessness item (s4a or s7c) for a new context, for example a hump bridge or a vertical circle with a string. Vary the context of the second friction-limit task.
4. **Target:** s7, "How does the International Space Station stay in its orbit?".
   **Evidence:** "Open NASA's page … and find in it the altitude … and the electrical energy".
   **Problem:** the task depends on a live external page. The solutions record a check date (16 Nov 2026) and accept "values the student read", which covers a change. Offline or on a phone in a lesson the student cannot do parts a and d.
   **Fix:** also print the two source excerpts in the task or in a closed "Source extract" box.
5. **Target:** s9a criterion `graph_read`.
   **Evidence:** the shared key reads "slope or other quantity… two points on the line that are far apart", but the detail is "The length of the rod… and the angle… are read from the figure."
   **Problem:** the key does not match what is assessed.
   **Fix:** use a text criterion with `tag` graph.
6. **Target:** s3a model answer.
   **Evidence:** "When the period halves from $1.20\,\text{s}$ to $0.60\,\text{s}$…"
   **Problem:** 1.20 s is not a measured period (the table has 1.10 and 1.30).
   **Fix:** use 0.60 s and 1.30 s (5.42 N against 1.19 N, ratio about 4.6 for a period ratio of 2.2, so about the square) or 0.70 s and 1.40 s.
7. **Target:** s1 and s6 have no figure.
   **Problem:** geometry is described only in text (trailer distances, loop heights). That is authentic, but a student who cannot sketch it loses time.
   **Fix:** optional unlabelled-answer sketches, as s8 and s9 already have.

## Positive findings (checked, no change needed)
- Distractor feedback in lt-1…lt-6, virhe-momentti, lue-kuvaaja, maalari, satelliitin-voimat and tarkistus-1 names the misconception (centrifugal force, "longer distance, bigger force", weightlessness as no gravity).
- Numeric mistake values match real errors: h in place of r, seconds against hours, the diameter, the weight left out. I verified them (e.g. 113.4 N, 88.8 N, 500.3 N, 2299 N).
- The Sovella tasks name no model in titles or prompts. The rubric points sum correctly (142 in all, as teacher.md says). The tasks rise in demand within each task. The five word-heavy tasks (s1d, s2d, s4, s5, s6d) assess observable reasoning.
- s5 is a good error-analysis task: the report's 142.9 g against a correct 114.3 g, and the friction excuse refuted.
- s3 covers data to linearisation to slope to extrapolation with uncertainty. s6 links to FY4 energy.
- Common mistakes are real and specific. Model solutions follow the seven-step rule.

## Scores (EDITORIAL_QUALITY_STANDARD, dimensions 2–6, 10 phone use of tasks)
- 2 Conceptual clarity: 4 (the N/kg slip; otherwise no centrifugal-force or weightlessness traps)
- 3 Pedagogical effectiveness: 4 (no committed prediction before the evidence; the hook is not closed by the investigation)
- 4 Exercise quality and variety: 4 (strong tasks; some overlap in technique and context)
- 5 YO readiness: 5 (point division, source task, graph and fit, a long task with parts of rising demand)
- 6 Experimental reasoning and data analysis: 5 (s3 and s5)
- 10 Phone use of tasks (pedagogy part): 4 (not captured; text-only geometry in s1 and s6; the s7 web dependence)
