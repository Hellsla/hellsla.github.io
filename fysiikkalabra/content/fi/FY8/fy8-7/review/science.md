VERDICT: PASS
CONTENT-HASH: 96ab941842444297

## Blocking

## Polish
- inquiry.json (ennuste-1, feedback on the "tasaantuu" option): "Ylätilassa on koko ajan vain $55\,\%$" is not true below the threshold, where N₂ is 33 % at 0,5 W. Fix: "Kynnyksen jälkeen ylätilassa on vain …". Carried over from round 1.
- lesson.md (Kvanttirakenteiden sovelluksia) and exit-ticket.json (2nd answer): "kaivon paksuus valitsee aallonpituuden". The material sets the range and the thickness tunes the wavelength within it, so "säätää" is more accurate. Carried over.
- lessons/FY8/fy8-7/figures.py:298: the option figures label the output $P_\text{L}$, but the sim and its boxes use $P_\text{ulos}$. Use one symbol. Carried over.

## Checked
- The round-1 blocking item is fixed. In siirto, the energy difference now "muuttuu kuidun sisäenergiaksi", the task states that the temperature stays constant under cooling, and it asks for the heat output to the cooling (lämpöteho). The hints, the mistake feedback and the solution say the same. My answer is 96,3 W, rounded up to 97 W because the task asks for a minimum. The mistake values are 87,9 W and 1096 W.
- I recomputed every number of lesson-answers.py in one script with my own formulas, and every one agrees:
  - photons per second on the rate graph: 2,04, 2,68 and 3,27·10¹⁵ s⁻¹
  - the worked example: 3,18·10¹⁵ s⁻¹ → 3,2·10¹⁵ s⁻¹, at 633 nm
  - photon energies 1,96, 1,91, 3,06 and 1,79 eV
  - CdSe band gap 1,74 eV ↔ 713 nm, and the five quantum-dot energies
  - virhe: the right answer is 1,34·10¹⁶ s⁻¹; the wrong 1,3·10²⁵ s⁻¹ would mean 5 MW
  - tarkistus-2: 532 nm, with mistake values 397 nm and 228 nm
  - both pysähdy tasks: 1,9 keV, and 2,76 eV giving a 1,0 eV excess.
- The sim's code changed since round 1, but only in drawing (commit 9814a1d: glow, beam gradient, point marker). model(), state() and simState are unchanged.
- The sim's model matches the rate equations I derived myself:
  - three levels: N₂ = Wτ/(1+Wτ), held at 55 % above the 1,22 W threshold, with P_out = 100 mW·(Wτ N₁ − N₂)
  - two levels: N₂ = Wτ/(1+2Wτ), always under 50 %
  - no mirrors: inversion but no beam.
  - The howto, model and calc boxes and sim-spec.md say the same.
- koe-1/2/3: levels and mirrors are locked and only P varies. simState gives n2, inv and Pout. At 1,0 W, N₂ is exactly 50 % and the sim shows no inversion, which matches "N₂ ≤ 50 %" in the johtopäätös.
- ennuste-1 and -2, kertaus, kvanttipisteet, virhe and tarkistus-1 each have exactly one correct option. Each distractor is really wrong and its feedback gives the right reason and model values.
- The physics of spontaneous and stimulated emission, inversion is right: no inversion by heating, and the two-level limit is stated with its condition (same resonant pump light). So are the ruby's metastable level (ms against 10⁻⁸ s), the threshold of the cavity, and the laser diode's bands.
- The rate graph and the qdots figure are to scale, and the inversion figure shows 7 > 4.
- Tunnelling, the STM, flash memory, superconducting qubits, the 2025 and 2023 Nobel prizes and alpha decay are correct at this level (C). The scope fits the slot's LOPS and täsmennys, and quantum-dot sizes stay qualitative.
- The exit ticket, the tarkistus-3 model answer, the summary and the learn goals agree with the theory.
