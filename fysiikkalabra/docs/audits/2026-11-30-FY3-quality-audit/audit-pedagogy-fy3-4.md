VERDICT: PASS
CONTENT-HASH: 4957ba77ce7242ed
Mode: audit (full)

## Blocking
none

## Findings (Critical / Major / Minor)
Critical 0, Major 0, Minor 6.

- Minor, inquiry.json pred-3 + reflect: the container-shape misconception (the lesson's key conceptual point) is never tested by evidence. The simulation has no container-shape variable, so the verdict comes straight from the option feedback and theory. Reflect asks the student to compare "ennusteitasi mittauksiisi" for pred-3, but no measurement exists. Fix: name pred-3 as resolved by the derivation in the reflect prompt, or add a "vain astian muoto muuttuu" mode to the sim.
- Minor, inquiry.json check-c2: it repeats pred-3 (same scenario, 1,0 m instead of 2,0 m) and so tests recall of the verdict, not transfer. Fix: change the context, e.g. a tall thin container against a short wide one with different depths, or a sloped vessel.
- Minor, inquiry.json hook: "Padon muuria ja tärykalvoasi kuormittaa sama asia: vesi, jota on yläpuolella" gives the mechanism before the student commits. Fix: end the paragraph at the felt pressure and let the question ask what causes it.
- Minor, sim lead (capture #2): the visible line "Jokainen syvyysmetri lisää painetta ρg · 1 m verran" states the slope that exp-1's numeric task asks the student to read from data (sim-spec says the slope is not printed). Fix: move it behind Laskennan selitys.
- Minor, lesson.md "Mistä paine syntyy?" (about 160 words, one paragraph) and "Yleinen virhekäsitys" (three misconceptions in one paragraph): over the 120-word, one-idea rule. Fix: split at "Tätä nesteen painosta syntyvää..." and one paragraph per misconception.
- Minor, inquiry.json pred-3 feedback and the reflect page: "Teoriatiivistelmä" names a stage that the page calls Teoria. Fix: "Teoria".

## Checked
- Path: goals covered (p = F/A, hydrostatic pressure, p = p0 + ρgh as a line with a constant term, force perpendicular). The dam question is answered in "Ilmanpaine ja ylipaine".
- Predictions 1 and 2 can be refuted by exp-1 and exp-2; wrong options' feedback repairs the specific misconception, with figures.
- Variable control in exp-1 (rho locked) and exp-2 (h locked) is clean; the exp-1 numeric task has real mistake values (Pa, total/depth).
- The worked example has seven stages, one idea each, and includes a unit conversion and a check.
- Etsi virhe and the Hg barometer transfer are authentic; hints are progressive.
- Finnish reads well; no case errors found in the quoted text.
- 390 px captures: figures legible, sim readout understandable, nothing clipped.
- The deterministic "answer positions" FAIL is outside my findings; options are shuffled at runtime.
- Core workload is about one lesson (optional items are marked).

## Scores
- 2 Conceptual clarity: 4. Clean derivation and a good ylipaine treatment; the container-shape idea is only argued.
- 3 Pedagogical effectiveness: 4. Strong sequence; a small premature disclosure in the hook and the sim lead.
- 4 Exercise/check quality (checks and inquiry tasks only; the exercise set is not judged here): 4. Misconception distractors are good; check-c2 repeats pred-3.
- 5 YO readiness: 4. A graph-slope task and an explain task are present.
- 6 Experimental reasoning: 4. Variables are controlled and the line is interpreted; the model-versus-measurement distinction is stated; pred-3 has no evidence.
