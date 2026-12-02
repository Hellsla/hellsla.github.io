VERDICT: PASS
CONTENT-HASH: 097b6275db3d0571

## Blocking
(none)

## Polish
1. inquiry.json `mittaus`/`epavarmuus` (stage tutki) — the student must see slope A = mu0 N/l and the uncertainty-sum rule before the Teoria stage, where both appear; only the hints supply them, and the prior-knowledge list has neither. Fix: hint 1 of `mittaus` states B = mu0 (N/l) I outright, and `epavarmuus` hint 2 keeps the rule (already there). Alternatively move both after `teoria-osa`. [Minor, borderline Major]
2. inquiry.json activities — the wire's circular field, the right-hand rule and the 1/r law (half the slot's goals) are never investigated: both predictions and both experiments are about the coil. They are met only in the Pysahdy items and tarkistus-1/2. Fix: add one optional prediction on the compass around the wire (the photo `compass-needles-wire` already exists), tied to the hook. [Minor]
3. inquiry.json `pohdi` (optional) — asks for "three means" (current, turn density, iron core) but no activity investigated the iron core; the answer rests on theory alone. Fix: say "tekstin perusteella" or add the core as a second sim option. [Minor]
4. Workload: both `mittaus` and `epavarmuus` are core (not optional), after two experiments and a conclusion, with 20 exercises to follow. About 70–80 min for a typical student. Fix: make `epavarmuus` optional or fold it into `mittaus` as part (b). [Minor]
5. inquiry.json `virhe` option 4 ("Laskussa ei ole virhettä…") is a weak distractor; replace it with a plausible slip, e.g. "mu0 pitäisi olla 4π·10⁻⁷ ilman yksikköä". [Minor]

## Checked
- Path: prerequisite is the chapter on magnets; Ørsted hook → retrieval via the compass → predictions → experiments → theory; the opening question is answered in `ydinajatus` and the reflect.
- Both predictions commit before evidence; every wrong option's feedback names the model value and the misconception (N total vs density; uniform to the ends; zero outside).
- Experiments vary one quantity each with locked parameters; the sim sums turn fields, so it can refute the prediction (finite-length ends emerge from the model, not just the formula).
- Sim at 390 px: picture, graph B(x), controls, readout and the three closed boxes are legible; visible lead ≤ 30 words.
- Worked example has 7 stages, one step each; the question comes last; numbers verified (12,6 mT, 251×).
- Pysahdy items, exit ticket and tarkistus-1/2 are correct (N/S pole by right-hand rule checked); multiple-choice distractors are misconception-based.
- Mittaus data and fit consistent (A≈2,465 mT/A, mu0≈1,23, 1,7 %); solutions step by step with units.
- Finnish, cases after number+unit and glossary terms OK.

## Scores
- 2 Conceptual clarity: 4 — staged, right-hand rule drilled, common mistakes addressed; wire half is only told.
- 3 Pedagogical effectiveness: 4 — real predict-test-explain loop for the coil; wire strand and iron core not investigated (Minor).
- 4 Exercise quality (lesson-level tasks only): 4 — varied, feedback repairs; one weak distractor (Minor).
- 5 YO readiness: 4 — unit conversions, uncertainty, field combination.
- 6 Experimental reasoning and data analysis: 4 — controlled variables, fit slope to mu0, uncertainty; concepts arrive before theory (Minor/Major borderline, finding 1).
