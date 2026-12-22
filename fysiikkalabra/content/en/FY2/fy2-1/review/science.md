VERDICT: PASS
CONTENT-HASH: aab17f65c772eaca

## Blocking

## Polish
- lesson.md:14 (hydropower caption): "the potential energy of water turns into kinetic energy in the turbine". The water gains kinetic energy on its way down, and the turbine takes energy from the water. Fix: "the water's potential energy turns into kinetic energy, the water turns the turbine, and the generator produces electrical energy".
- inquiry.json:276 `data`: "The ball and the floor form an isolated system". check-3's model answer correctly includes the air. Fix: "The ball, the floor and the air form an isolated system" so the two texts agree.
- inquiry.json:361 `virhe`, correct option's feedback: "The thermal energy is equal to the original kinetic energy". Fix: "The increase in thermal energy is equal to …" (the brakes had thermal energy before braking).

## Checked
- I recomputed the simulation independently: midpoint integration along the track, 0.1 ms steps, constant friction μmg, my own code. Exp-1 at t = 1, 2, 3 s gives E_p/E_k = 63/918, 862/119 and 424/557 J. Exp-2 gives mechanical energy 981/469/143 J and thermal energy 0/512/838 J at t = 0, 8 and 16 s. The total is 981 J = m·g·h₀ throughout. These match the model answer, the feedback and lesson-answers.py to the joule.
- sim.js uses the bead-on-curve equation with tangential friction μmg/√(1+h′²) in x. That is correct for the stated model, and the box states the model's limits (constant friction per metre, no air resistance). simState gives Ep, Ek, Eth and Ekok. The experiments lock kitka and h₀ and vary only t, and 0.5 s slider steps reach every suggested moment. The English sim interface matches the experiment text (capture exp-2 at 390 px).
- Inquiry numbers: data 0.29 J; siirto 335 kJ (rounding to 340 stays within 2 %); check-2 2380 J (2.4·10³ J is a 0.8 % error); worked example 120 J; exit ticket 3.8 kJ; kertaus 0.080 kg. All mistake values and hints are consistent. The per-bounce losses 0.12, 0.10 and 0.07 J are about a fifth each, as the solution says.
- Each choice item has exactly one correct option, and the distractor feedback is physically right in pred-1, pred-2, exp-1, exp-2, kertaus, virhe, check-1 and check-kitka.
- Figure *sailyminen* is to scale, as it says: 0.16 px/J, with bars of 800, 300+450+50 and 700+100 J. The middle skater sits at about 0.39 of the rim height, which matches 300/800.
- The worked example is solved symbolically first. The kJ→J conversion is right, the rounding reason holds and the energy check closes (720 + 120 = 840 J).
- Heat and thermal energy follow the guardrails: net transfer from warmer to colder, friction creates no energy, and the FY2 term "thermal energy" is used.
- Scope: no E_k/E_p expressions, W = Fs, Q = cmΔT or first law. The formula section is named after its law.
- The English text agrees with the Finnish review's version in physics and numbers.
- I ran `reviews.py hash fy2-1 --lang en` at the start and at the end: aab17f65c772eaca both times.
