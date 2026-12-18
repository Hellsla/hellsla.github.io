VERDICT: PASS
CONTENT-HASH: b95a8b5440b9bc8e

## Blocking

## Polish
- lesson.md:143 (crane caption): "the load's potential energy increases" names E_p, which the FY3 scope note puts in FY4, while the body text says "the energy of a lifted object increases". Fix: "the energy of the load increases".
- inquiry.json joule, correct option: "(within the accuracy of the measurement)" does not fit its own feedback, which says the shortfall is systematic (heat lost to the surroundings). Fix: "almost exactly as much as the weight does work".
- lessons/FY3/fy3-2/sim-spec.md: "työ muuttuu lämmöksi" breaks the heat-into guardrail. This is a developer file and the sim's model box is already right. Fix: "muuttuu sisäenergiaksi, joka siirtyy lämpönä ympäristöön".
- sim readout: P has one decimal (e.g. 120.0 W) while W has none. Fine for model values, but it suggests more precision than the inputs have. Optional: show P with the same precision as W.

## Checked
- I recomputed every number in one script: G = 98 N; pred-1 600/1200 J; pred-2 120/30 W; pred-3 1.96 kJ; spring 4.0 J; check-1 ratio 3; check-c2 98/589/491 J; check-2 180 J (mistakes 240 and 120); siirto 240 W (mistakes 9.6 and 0.24); exit ticket 20 J. All agree.
- Joule table: 19.6 J per drop (about 2 kg over 1 m), rows proportional; 4.16 J per gram per kelvin (1850) and 4.19 today are right.
- Definitions: work only from the force along the motion; power P = W/t = Fv (the stated condition is enough); heat is energy in transfer; the sauna sentence and the sim model follow the guardrail wording.
- Every prediction and check has exactly one correct option. Each distractor's feedback names the real error (perpendicular force, average force, time vs work, heat-as-substance).
- Worked example: symbolic first, cm converted to m, two significant figures with the reason given, the average-force check is a real check. The spring figure is to scale (0.05 m = 75.5 px, 10 N = 43 px).
- work-graphs, carry-lift and lift-work figures: forces and paths agree with the text; F = G drawn as equal arrows for steady lifting.
- sim.js implements W = Fs and P = W/t. The box moves at constant speed, consistent with the "friction equals pull" model box. Speed changes only the animation pace. The box calls readings model values and says the sim does not prove the formula.
- Experiments: exp-1 locks F and t and varies s; exp-2 locks F and s and varies t. simState gives W and P, and the slider steps reach every suggested value (5, 10, 20).
- Scope: W = Fs, (s,F) area, W = mgh via G = mg; no Newton's laws, vectors or cos α in the calculations ("component along the displacement" is a fair qualitative simplification, C).
- Hash checked at start and end (b95a8b5440b9bc8e, --lang en).
