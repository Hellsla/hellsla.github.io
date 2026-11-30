VERDICT: PASS
CONTENT-HASH: 88ddf48a88710cdc

## Blocking

## Polish
- inquiry.json:siirto solution "Answer" — the minimum heat is 96.31 W and the task asks for an "at least" value. The house rounding rule (P7: round an "at least" value up) gives 97 W rather than 96 W. "At least 96 W" is still a true statement, and both values are inside the 2 % tolerance — fix: either give 97 W, or say why 96 W is kept.
- lesson.md:361 (Tunnelling) — "awarded for the discovery of quantum tunnelling and the quantisation of energy in such circuits" can be read as saying that tunnelling itself was discovered in 2025. The 2025 prize was for *macroscopic* quantum tunnelling and energy quantisation in an electric circuit — fix: "for the discovery of macroscopic quantum tunnelling and energy quantisation in such a circuit".
- lesson.md:135 — "even in warm matter the lower level always has more atoms": this holds in thermal equilibrium, which the context implies (C). It could be stated in two words ("in thermal equilibrium") if the text is edited anyway.

## Checked
- One script (scratchpad fy87/r.py) recomputed every lesson and inquiry number independently and printed lesson-answers.py beside it. All agree: worked example 3.18e15 1/s → 3.2e15 (2 s.f. from 1.0 mW), 632.7 nm; pulse 1.9 keV; 450 nm dot 2.76 eV, excess 1.0 eV; bulk CdSe 713 nm; 633 nm → 1.96 eV.
- Sim model is consistent with the rate equations. Three-level: Wτn1 = n2 gives n2 = w/(1+w), the threshold 2n2−1 = 0.10 gives 1.22 W, and P_out = 12.5/35/80/125/170 mW. Two-level: n2 = w/(1+2w) gives 33.3/40.0/45.5 %, with no inversion. Without mirrors: 66.7/83.3 % with no beam. The sim.js code, the calc/model boxes, sim-spec and every prediction feedback match.
- Experiments: koe-1/2/3 lock `levels` and `mirrors` and vary only P. simState gives n2, inv and Pout at those values. At 1.0 W, n2 = n1 = 50 % gives inv = 0, which matches the conclusion's "N2 ≤ 50 %".
- Predictions: exactly one correct option in each; each distractor's feedback has the right physics and numbers.
- Rate graph is to scale: line through the origin to 3.52e15 at 700 nm; pixel positions of the 405/532/650 points (2.04/2.68/3.27e15) checked.
- Quantum-dot figure: radii proportional to d (5.5 px/nm); energies 2.58/2.34/2.18/2.07/2.00 eV correct. The interpret task's "not inversely proportional" feedback is right.
- virhe: right value 1.34e16 1/s; the wrong value 1.3e25 × 3.73e-19 J ≈ 5 MW is right. siirto 96.3 W, mistakes 87.9 and 1096 W. tarkistus-2: 532 nm, mistakes 397 and 228 nm.
- Physics claims: stimulated emission (same energy, direction, phase; incoming photon not absorbed; energy conserved), two-level limit of one half, ruby three-level scheme (E2 lifetime ms ≈ 3e5 × 1e-8 s), threshold, coherence, laser diode bands. Safety: the misconception text correctly says the danger is power density, not photon energy.
- Scope: within FY8 laser/quantum structures. The size–gap link is kept qualitative; tunnelling is optional, as the slot says.
- Internal consistency: summary, exit ticket, model answers and sim boxes say the same as the theory. Nobel Chemistry 2023 statement correct.
