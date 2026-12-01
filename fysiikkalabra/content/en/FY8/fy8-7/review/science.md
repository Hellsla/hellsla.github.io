VERDICT: PASS
CONTENT-HASH: 1b5cc501ec905102

## Blocking

## Polish
- inquiry.json:siirto prompt/solution — "how much heat is produced in the fibre per second" treats heat as something a body produces or holds. The solution's own principle, that the energy difference becomes internal energy of the fibre, is correct. In steady state the same power leaves as heat to the cooling, so the number is right — fix (optional): "at least how much energy per second becomes internal energy of the fibre (and must be removed as heat)".
- lesson.md:361 (Tunnelling) — the 2025 Nobel Prize in Physics was for *macroscopic* quantum tunnelling and energy quantisation in an electric circuit. The current wording can be read as saying that tunnelling itself was discovered then — fix: add "macroscopic".
- lesson.md:135 — "even in warm matter the lower level always has more atoms" holds in thermal equilibrium, which the context implies (C). If the text is edited anyway, add "in thermal equilibrium".

## Checked
- Round 1 fix: siirto minimum heat P_L(λ_L/λ_p − 1) = 96.31 W. 97 W is rounded up as an at-least value (P7), with two significant figures from 1.0 kW, and the solution says why. 96.3 W stays inside the 2 % tolerance. The mistakes 87.9 W and 1096 W and hints 1–3 are consistent. The photon energies 1.27 and 1.16 eV in the reasonableness check are right.
- One script recomputed every number in lesson.md and inquiry.json with my own formulas and printed lesson-answers.py beside them. All agree: worked example 3.18e15 1/s → 3.2e15 and 632.7 nm; pulse 1.91 eV and 1.9 keV; 450 nm → 2.76 eV, excess 1.0 eV; bulk CdSe 713 nm; 633 nm → 1.96 eV; tarkistus-2 532 nm (mistakes 397 and 228 nm); virhe 1.34e16 1/s, and the wrong value 1.34e25 1/s ≈ 5 MW.
- Sim rate equations: three-level n2 = w/(1+w), threshold 0.55/0.45 = 1.22 W, P_out 12.5/35/80/125/170 mW. Two-level n2 = w/(1+2w): 33.3/40.0/45.5 %. Without mirrors 66.7/83.3 % and no beam. The sim.js code, the model and calc boxes, sim-spec, the prediction feedback and the conclusion's model answer all agree.
- Experiments: koe-1/2/3 lock levels and mirrors and vary only P, and simState gives n2, inv and Pout at those values. At 1.0 W, n2 = n1 gives inv = 0.
- Each prediction, the interpret task, tarkistus-1, virhe and kertaus has exactly one correct option, and every distractor's feedback has the right physics and numbers.
- Rate graph to scale: points 405/532/650 nm at 2.04/2.68/3.27e15 1/s, line to 3.52e15 at 700 nm. Quantum-dot figure: radii proportional to d, energies 2.58–2.00 eV.
- Physics: stimulated emission (incoming photon not absorbed, energy conserved), the two-level limit of one half, ruby's metastable level (ms ≈ 3e5 × 1e-8 s), threshold, coherence, laser-diode bands, and laser safety as power density.
- Scope: inside the FY8 laser and quantum-structures content. The size–gap link is qualitative and tunnelling is optional, as the slot says.
- Summary, exit ticket, model answers and sim boxes are consistent with the theory.
