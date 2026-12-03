# Pedagogy audit (EN): fy9-sahkokentta "Electric field and the capacitor"

VERDICT: PASS (0 Critical, 0 Major, 7 Minor)
Unit hash audited: 2c8e64e6c3a1c418. Scope: unit.md, inquiry.json, teacher.md and the eight Sovella tasks with solutions. Figures were not viewable, so the figure-dependent tasks (aineisto, lue-kuvaaja, s7, s8) are judged from the text only. I recomputed every numeric answer and every distractor value (spark 9 kV / 0.9 µC / 4 mJ, electron 7264 km/s, 35.95 µN, 6.008 pN, 1690 V, 3.865 h, 112.6 mJ, s1 0.493 mN / 18.7 nC / 6.35 cm, s2 184.5 pF / 804 V / 0.334 mJ, s3 data against C = ε0A/d + 22 pF, s5 powers, s6 40.2 km/s / 87.5 mN / 349 m/s, s7 2.41·10^11 m/s² / 98.2 km/s, s8): all correct. The English is clear and usually idiomatic.

## Scores (1-5)
- 2 Conceptual clarity: 5. The opening spark is built from E, U = Ed, C, and W = ½CU² and is answered at the end of the Key idea. Field versus force, a disconnected versus a connected capacitor, and the LED reverse direction are the misconceptions the distractors repair.
- 3 Pedagogical effectiveness: 4. The Investigate task is a good data task, but its direction and method are given by the text and hints, so no prediction is refutable (see M5).
- 4 Exercise quality and variety: 5. Eight tasks across Coulomb, field, capacitor, data fitting, safety claims, report assessment, ion thruster and LED. Distractors are real slips (kV·mm, ½ missing, one phase only, efficiency inverted).
- 5 YO readiness: 5. Part II and Part III type tasks with sources and rubrics. s3 (linearise and interpret the constant term) and s5 (assess a report) are genuinely independent.
- 6 Experimental reasoning: 5. s3, s5 and s2d (a disconnected capacitor is still dangerous) are excellent.
- 10 Phone usability (from the text): 4. Long hint and criterion text, but split into short items.

## Findings
**M1 Minor. Untranslated Finnish exam reference.** unit.md Components and safety: "it is not in the MAFY tables, and an exam gives it in the task". An English reader does not know MAFY. Fix: "it is not in the formula booklet used in the exam" or add "(the Finnish exam formula booklet)".

**M2 Minor. Terminology drift.** The theory and the table use "dielectric strength" and E_max. s2b hint 2 and s4b hint 2 say "breakdown strength of air". Fix: use "dielectric strength" throughout, as in the glossary terms of the lesson.

**M3 Minor. Subscripts from Finnish.** s1 uses `F_\text{s}` (sähkövoima) and `\overline{G}` for the weight in the criteria, but the theory defines the electric force as `F_E` and the weight as `mg`. Fix: `F_E` and `G = mg`.

**M4 Minor. s4b wording "Estimate up to what length of air gap breakdown is certain".** The model answer calls 4 mm "a lower limit for the safety distance", which reverses the reading of "certain". The estimate also uses the rms 12 kV although breakdown depends on the peak value (about 16 kV). Fix: "Estimate the air gap across which breakdown occurs in the uniform-field model, and say whether this is a safe distance." The peak voltage can go in the note.

**M5 Minor. The Predict stage is a diagnostic and the Investigate item repeats it.** The task asks the student to read V(3 cm) and apply ½mv² = eU, which diagnostic 3 already practised, and s7c asks for almost the same calculation on the same figure (fy6-12/ex-vgraph). Fix: give the Investigate task a thing to predict (the direction of the electron and the shape of the speed against x) and make s7c use a different pair of points or a different quantity (for example, the time of flight).

**M6 Minor. s5b conclusion strength.** The criterion says the corrected 16 % "agrees with the manufacturer's value 15 % within the precision of the measurements", but the intensity of 1000 W/m² is assumed and unmeasured, and the difference is about 10 %. Fix: "is consistent with ... given the unknown light intensity".

**M7 Minor. Idiom in the Key idea.** "The tasks of the lesson start from the same idea" is a literal rendering, and "the body is a small capacitor with a capacitance of about 100 pF" is stated without a derivation. Fix: "All the tasks in this lesson rest on one idea", and add "(a body and its surroundings: a few tens of centimetres, so about 100 pF)".
