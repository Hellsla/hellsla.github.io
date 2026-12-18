VERDICT: PASS
CONTENT-HASH: 1878c6c10ac43a38

## Blocking

## Polish
- lesson.md:127 (heat-engine figure, `fy3-11-heat-engine.webp`): the caption says the arrows are to scale, Q1 : W : Q2 = 60 : 24 : 36. Measured outer widths are 156 : 56 : 97 px, which is 60 : 21.5 : 37.3. W comes out about 10 % too narrow (36 % of Q1 where the caption says 40 %). W + Q2 still matches Q1 to within 2 %, so the energy balance reads correctly. Fix: widen the W arrow to about 62 px in the 1600 px source. The heat-pump figure is to scale (50 : 107 : 156 ≈ 20 : 41 : 60).
- sim.js:1206 `tx()`: the readout always uses a decimal comma, so the English page shows "ΔV = 0,00 l" (seen in the 1280 px capture). This is presentation, not physics. Fix: choose the decimal separator by page language.
- lesson.md:302 (Summary): "A piston machine can repeat its work only if the gas is cooled" would read more exactly as "can do net work in a cycle only if…". Returning at the same pressure also repeats the motion, with W = 0.

## Checked
- Recomputed every number in one script (scratchpad fy311.py), all from my own model: sim cycles A and B (Q1 = 500 and 650 J, Q2 = 500 and 550 J, W = 0 and 100 J, η = 15.4 % ≈ 15 %); experiment 1 (ΔV = 2.00 l, W = 400 J, ΔU = 600 J, and the 600 J mistake equals p·V_final); prediction 1 (300 J, plus the 200/500/300 000 J distractors); the retrieval item 250 J; find-the-mistake 240 and 360 J; the city design 2000, 1250 and 800 MW, with 941 and 667 as mistake values; transfer 22.5 MW (mistakes 31.5 and 2.57); check-2 450 J (mistake 750 J); exit ticket 100 J, 18 kW and 42 kW; worked example 38.0 %, 310 MW, 88.0 %, 60 MW. All agree.
- The sim implements the model it states. Monatomic gas with ΔU = 3/2 Δ(pV) and ΔV = 2Q/(5p1). Heat in each phase of B: cooling 3/2 V2(p1−p2) out, isobaric return 5/2 p2ΔV out, reheating 3/2 V1(p1−p2) in. Q1 − Q2 = (p1−p2)ΔV, and η is published only when the cycle is done.
- Experiments: exp-1 varies Qin with the return method locked; exp-2 varies the return method with Qin and p2 locked. Every measured key (dV, dU, Q1, Q2, W, eta) is in simState.
- Exactly one correct option in each of kertaus, pred-1, pred-2, the exp-2 question, virhe, check-1 and check-c2. Every distractor's feedback is physically right and quotes the model's own numbers.
- Sign convention: in the first law W is work done on the gas, and this is applied the same way in the theory, summary, prior, kertaus, virhe and the calc box.
- Guardrails: COP is not called an efficiency; electrical and overall efficiency are kept apart in CHP; the heater sends practically 100 % of its energy to internal energy; no wording of energy turning "into heat". The Carnot dependence is given qualitatively as "can" (C, a fair simplification).
- The worked example solves symbolically first, and its significant figures and energy-balance check are right. The reason given for lower CHP electrical efficiency (condensing at a higher temperature) is correct.
- Scope: the slot explicitly allows cyclic processes as a qualitative topic, with no calculated cycles beyond pΔV.
- The pv-work figure is marked schematic and the piston figure "not to scale"; both match the formulas.
- Hash checked at start and end: 1878c6c10ac43a38 both times.
