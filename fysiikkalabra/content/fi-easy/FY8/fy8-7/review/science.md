VERDICT: PASS
CONTENT-HASH: 9d457b012f2dc58a

## Blocking

## Polish
- lesson.md:109 — "Useimmat laserdiodit ovat kvanttikaivolasereita. Niissä kaivon paksuus valitsee aallonpituuden": the wavelength depends on the well material too, so the thickness alone does not set it (C at this level) — optionally "kaivon paksuus säätää aallonpituutta".
- lesson.md:38 — "Lämpimässäkin aineessa alemmalla tasolla on aina enemmän atomeja": true in thermal equilibrium, which is the intended context (C) — optionally "lämpötasapainossa".
- assets/sims/fy8/fy8-7/sim.js:1111–1116 — the pump photons are drawn green in the two-level medium too, where the lesson says the pump light has exactly the laser transition's energy. This is presentation only, and the model is right — optionally use the laser colour when `levels === 2`.

## Checked
- Rate-equation model in sim.js `model()` = lesson-answers.py `model()` = sim `calc` box: three levels n2 = Wτ/(1+Wτ), two levels Wτ/(1+2Wτ); clamped at n2 = 55 % above threshold; P_out = 100 mW·(Wτn1 − n2), continuous at the threshold 0,55/0,45 W = 1,22 W. simState gives n2, inv and Pout at every experiment's initial and locked values.
- Recomputed: koe-1 0/12,5/35/80/125/170 mW; koe-2 33,3/40,0/45,5 %; koe-3 66,7/83,3 % with no beam. All the feedback and the johtopäätös numbers agree.
- ennuste-1 and ennuste-2: one correct option each. Every distractor is refuted by the model values, and its feedback gives the right mechanism (the pump stimulates emission in a two-level medium; the losses set the threshold).
- Worked example: 1,96 eV → 3,1399·10⁻¹⁹ J → 3,18·10¹⁵ 1/s → 3,2·10¹⁵ (two figures from 1,0 mW). λ = 633 nm is the He-Ne line. It is solved symbolically first.
- rate-graph: N/t = Pλ/hc gives 2,04, 2,68 and 3,27·10¹⁵ 1/s. The pixel positions of the points, the line (through the origin, 3,52 at 700 nm) and the grid check out, so the figure is to scale as it says.
- qdots: hc/λ = 2,58, 2,34, 2,18, 2,07 and 2,00 eV. The radii are proportional to d (to scale as it says). Bulk CdSe 1,74 eV → 713 nm. Pysähdy 2: 2,76 eV, difference 1,0 eV. Pysähdy 1: 1,91 eV, 1,9 keV.
- siirto: 1000 W·(1070/976 − 1) = 96,3 W → 97 W (a "vähintään" value rounded up, per house rule). The mistakes 87,9 W and 1096 W are right. It uses sisäenergia and lämpöteho correctly.
- tarkistus-2: 2,33 eV → 532,19 nm; the mistakes 397 nm and 228 nm are right. virhe: 1,34·10¹⁶ correct, 1,3·10²⁵ wrong, ≈ 5 MW. kertaus: 1,96 eV.
- Physics claims: stimulated emission (the incoming photon is not absorbed, energy is conserved), two-level limit of one half, ruby (694 nm, metastable level lasting ms, 3·10⁵ × 10⁻⁸ s), semiconductor lasers use bands, the misconception about laser hazard, tunnelling (figure, STM, flash memory, alpha decay). The Nobel prizes (chemistry 2023, physics 2025) are stated correctly.
- Scope matches the FY8 täsmennys (laser, quantum structures, tunnelling optional). Exit ticket and tarkistus-1/3 match the theory.
