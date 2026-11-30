VERDICT: PASS
CONTENT-HASH: a8ad88b33cc81285

## Blocking

## Polish
- inquiry.json:401–413 (check-3) — the prompt asks why the *pump* warms more, but the model answer and criterion 3 explain why the *air* warms more. They do not say that the pump body is warmed by heat from the hot air, and that fast pumping makes the air hotter, so energy reaches the walls faster than the walls can pass it on to the room. As written, "less heat leaves → the pump is hotter" could read as a contradiction. The lesson treats pump and air as one throughout, so this is a fair simplification (C). Fix: one added sentence in the model answer.
- inquiry.json:369 (check-c2, last option's feedback) — "Se mittaa hiukkasten keskimääräistä liike-energiaa" is said of a stone and water. The theory says it more carefully ("kuvaa lämpöliikkeen voimakkuutta"; mean kinetic energy only for a gas). Fix: use the theory's wording.
- lesson.md:139 — "Kuuman kipinän lämpötila on tuhansia asteita": grinding and sparkler sparks are about 1000–2000 °C. Fix: "yli tuhat astetta".
- inquiry.json:17 / :339 — the cooling of the valve is put down to adiabatic expansion alone. It is mainly the air left in the tyre expanding while it pushes the air ahead of it out. At this level that is a fair simplification (C); no change needed.

## Checked
- Recomputed every number in one script (scratchpad chk.py): the retrieval task 9,0 J and its distractors 900 J and 90,1 J; siirto 5,4 J with its mistake values 6,6 and 599,4; check-2 30 J with its mistake values 230 and 10; the worked example 110 J; Etsi virhe 160 J; exit ticket 180 J; pysähdy −30 J. All agree.
- Ran the sim in Playwright from the rebuilt fi-easy preview:
  - insulated, slow: W = ΔU = 13,1 J, T = 330 K, ΔT = 37 K
  - insulated, fast: W = 19,1 J, ΔT = 53 K
  - ΔT/W is 2,79 K/J in both cases
  - conducting, slow: W = 12,4 J; Q reaches −12,4 J once T is back at 293 K, and then p/p₀ = 1,33
  - the slow push takes 19 s, and a repeat run gives the same numbers
- The sim's model matches my own calculation:
  - heat capacity C = 0,50 g · 718 J/(kg·K) = 0,359 J/K
  - a slow adiabatic push gives 328,9 K and W = 12,8 J, so the 330 K is within 40-particle noise
  - the slow conducting push does a little more work than an isothermal one (12,1 J), which is consistent
  - mean speed over piston speed is about 53 (slow) and 3,5 (fast), as the text says
- Sim code:
  - the piston bounce v' = 2w − v gives exactly W
  - the wall's diffuse re-emission (cosine-law direction, Beta(3/2, 3/2) split from a uniform point in a disk) and the Gamma(3/2) start values are the right equilibrium for f = 5
  - with γ = 1,4 the model fits air
  - ΔU = Q + W holds by bookkeeping
- The limits are stated in the model box: model values, 40 particles that do not collide, rotation not shown, no friction, run-to-run spread.
- Each experiment's setup isolates the varied parameter (push, then wall), and simState gives W, Q, dU, dT, T and p for the measurement tables.
- Every prediction and check has exactly one correct option, and each distractor's feedback says correctly why it is wrong. pred-2's numbers come from the sim.
- ΔU = Q + W: the condition that kinetic and potential energy stay the same is stated, and the sign convention is the same in theory, figures, worked example, solutions and exit ticket.
- Definitions follow the guardrails:
  - heat is energy in transfer
  - internal energy is not the same as temperature
  - ice melts at 0 °C only when pure and at normal pressure
  - an isolated system's total energy stays constant
  - no "lämmöksi" anywhere
- Scope fits FY3: work is W = Fs only, no E_k formulas, and only the first law.
