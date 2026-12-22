VERDICT: PASS
CONTENT-HASH: 6d969f889762cd7c

## Blocking

## Polish
- inquiry.json:simulaatio howto — at "normal" speed the model runs at a quarter of real time (sim.js `SLOW = 0.25`), but the text says only that the speed "changes only the pace of the display". If a student times a turn with a clock, they get 4 T — add "the animation is slowed down; the time axis and readings are model time".
- sim-spec.md and the comment in sim.js — they say the dot and cross show the "induced current", but the model has no load and no current. The model box says "direction of the induced voltage", which is right — make the spec say the same.

## Checked
- The sim.js change (diff against origin/main) is drawing only: background, pole blocks, coil shadow, axle end, side shadows, trace glow, halo. Physics, controls, `simState` and positions are unchanged.
- I compared the before/after captures with this page's sim at 1280 px. At θ = 208°, Φ = −0.352 mWb and e = −1.19 V, which fits BA cos θ and e₀ sin θ. The dot sits at side p1 when e < 0, which agrees with v×B for a field from N to S and with Lenz's law. The velocity arrows lie along the normal.
- The model uses Φ = BA cos θ and a central difference for e = −NΔΦ/Δt; its peak, 2.513 V, equals NBA·2πf. The axes (±0.6 mWb, ±20 V) fit the extremes (0.60 mWb, 18.85 V).
- Experiments 1 and 2 lock N,B and N,f. The slider steps reach the requested values, and `simState` gives `e0` and `T`.
- I recomputed every number in one script and all agree with lesson-answers.py: example 4.8 V (peak 6.786 V); siirto 15.99 V and its four mistake values; kettle 12.30, 8.70 and 6.15 A; ratio 1.26 V·s; peaks 1.26/2.51/5.03 V and 1.26/2.51/3.77 V; 325 V and 163 V; the pysähdy answers.
- Each prediction has exactly one correct option. The distractors and their feedback in recall, find-the-error and check-1 are correct physics.
- The derivation from vBl uses the same θ, the directions in the derive figure are correct, and the phases in the Φ–e figure are right. The rms condition is stated (resistive load, power factor mentioned). The English matches the Finnish throughout.
- The packet's check results say "check_lesson.py has not been run"; not rerun, by the packet's rule.
