VERDICT: FAIL
CONTENT-HASH: c45d0a50e7994863

## Blocking
- inquiry.json:408 (siirto prompt), and the solution's Kysytty/Periaate/Järkevyys lines — **B (also definition 1)**. The task says the energy difference "jää kuituun sisäenergiaksi" and then asks "Kuinka paljon lämpöä kuituun syntyy sekunnissa". Under the guardrail, a body has internal energy, not heat. And 96 W leaves as heat (lämpöteho) only when the fibre's temperature stays constant, which the task never states. If the energy "stays" as internal energy, no heat leaves at all. — Fix: state steady operation and ask for the heat transfer rate, e.g. "Kuidun lämpötila pysyy vakiona, koska sitä jäähdytetään. Kuinka suuri lämpöteho kuidusta on vähintään siirrettävä jäähdytykseen?" In the solution, write "kuidun sisäenergiaksi muuttuva teho, joka siirtyy lämpönä jäähdytykseen" instead of "kuituun syntyvä lämpö". The answer 97 W and the mistakes are unchanged.

## Polish
- inquiry.json:76 (ennuste-1, "tasaantuu" feedback) — "Ylätilassa on koko ajan vain 55 %": below threshold N₂ is lower (33 % at 0,5 W). Write "Kynnyksen jälkeen ylätilassa on vain 55 %".
- lesson.md:109 and exit-ticket.json (2nd answer) — "kaivon paksuus valitsee aallonpituuden": the composition sets the range and the thickness tunes it inside that range. "säätää" is more accurate.
- Option figures fy8-7/opt-* label the output $P_\text{L}$, but the sim and the sim boxes use $P_\text{ulos}$. Use one symbol.

## Checked
- One script recomputed every number of lesson-answers.py with my own formulas: rate graph (2,04 / 2,68 / 3,27·10¹⁵ s⁻¹), worked example (3,18·10¹⁵ → 3,2·10¹⁵, 633 nm), 1,96 / 1,91 / 3,06 eV, CdSe 713 nm, quantum-dot energies, siirto 96,3 → 97 W (rounded up because the task asks for a minimum) with its mistakes 87,9 W and 1096 W, virhe 1,34·10¹⁶ (wrong 1,3·10²⁵ → 5 MW), tarkistus-2 532 nm (mistakes 397 nm and 228 nm), both pysähdy tasks. All agree.
- Sim rate equations: three levels n₂ = Wτ/(1+Wτ), clamped at 55 % above the threshold 1,22 W, P_out = 100 mW·(0,45w−0,55); two levels Wτ/(1+2Wτ) < ½. sim.js, sim-spec.md and the howto/model/calc boxes are consistent, and the 1280 px capture shows 33,3 % at 0,5 W.
- koe-1/2/3: the varied parameter is isolated (levels and mirrors locked) and simState gives n2, inv and Pout. Every model value quoted in the predictions, feedback and johtopäätös matches.
- ennuste-1 and -2, kertaus, kvanttipisteet, virhe, tarkistus-1: exactly one correct option each, and every distractor's feedback is right.
- Option figures: the correct figure has a threshold and then a linear rise, and the distractors match their texts.
- Physics of stimulated emission, inversion (no thermal inversion, the two-level limit stated with its condition), ruby lifetimes (ms vs 10⁻⁸ s), the cavity and threshold, and laser diodes as bands.
- Rate-graph and qdots figures are to scale (positions checked), and the inversion figure shows 7 > 4.
- Tunnelling text and figure, STM, flash, Josephson qubits, the 2025 physics and 2023 chemistry Nobels, alpha decay: correct at this level (C).
- Scope matches the slot's LOPS and täsmennys, and quantum-dot sizes are kept qualitative as the slot says.
- Exit ticket, tarkistus-3 model answer and the summary agree with the theory.
