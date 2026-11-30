VERDICT: PASS
CONTENT-HASH: 77cc501e153fb632

## Blocking

## Polish
- inquiry.json:422 — siirto's answer "vähintään" is given as $96\,\text{W}$ with the reason "two significant figures" only; the limit-value rounding rule (P7) is not addressed. Here 96 W is the safe statement (a lower bound that stays true; 97 W would overstate the minimum), but say so in one clause so the reader does not see a conflict with the "vähintään up" rule — add e.g. "pyöristetään alaspäin, jotta vähimmäisarvo pitää paikkansa".
- inquiry.json:293 — johtopaatos model answer: "Stimuloitu emissio purkaa ylätasoa yhtä nopeasti kuin pumppaus täyttää sitä" omits spontaneous emission (pump = stimulated + spontaneous in the sim's model, which is why $P_\text{ulos} = 100\,\text{mW}\cdot(W\tau N_1 - N_2)$). Say "stimuloitu ja spontaani emissio yhdessä purkavat …" or "ylimääräisen pumppauksen".

## Checked
- Recomputed in one script (own formulas) every number of lesson.md and inquiry.json against lesson-answers.py: example $3{,}2\cdot10^{15}\,\tfrac{1}{\text{s}}$ and $633\,\text{nm}$; rate graph 2,04 / 2,68 / 3,27 $\cdot10^{15}$; pysähdys 2000 photons, $1{,}9\,\text{keV}$; $2{,}76\,\text{eV}$, difference $1{,}0\,\text{eV}$; CdSe 1,74 eV → 713 nm; quantum-dot energies 2,58…2,00 eV; virhe $1{,}3\cdot10^{25}$ vs $1{,}34\cdot10^{16}$, $5\,\text{MW}$; siirto 96,3 W, mistakes 87,9 and 1096 W; tarkistus-2 532 nm, mistakes 397 and 228 nm. All agree.
- Sim model (sim.js) = lesson-answers.py = sim-spec = calc box: three-level $N_2 = \tfrac{W\tau}{1+W\tau}$, clamp at 55 %, threshold 1,22 W, outputs 12,5 / 35 / 80 / 125 / 170 mW; two-level $\tfrac{W\tau}{1+2W\tau}$ → 33,3 / 40,0 / 45,5 %; no mirrors 66,7 / 83,3 %, no beam. Continuous at threshold.
- Experiments: levels and mirrors locked, only P varied; simState gives n2, inv, Pout; at 1,0 W $N_2 = 50\,\%$ gives inv 0 (strict inequality), matching "$N_2 \le 50\,\%$".
- Predictions: exactly one correct option each; every distractor's feedback cites the right model values.
- Figures: rate-graph points and line to scale (checked pixel coordinates); qdot radii ∝ diameter; inversion figure $N_2 > N_1$ with 694 nm ruby line.
- Physics of theory: stimulated emission (copy of energy, direction, phase; incoming photon not absorbed), two-level limit 50 %, ruby three-level scheme and ms lifetime, cavity and threshold, semiconductor-laser caveat, quantum confinement qualitative and in scope; tunnelling optional; Nobel 2023 and 2025 statements correct.
- Model limits stated in the sim's model box (steady state, model values, heating ignored, $\tau = 1{,}0\,\text{ms}$, 10 % threshold).
- Checks, exit ticket and explain model answers agree with theory; worked example symbolic first, seven stages complete.
