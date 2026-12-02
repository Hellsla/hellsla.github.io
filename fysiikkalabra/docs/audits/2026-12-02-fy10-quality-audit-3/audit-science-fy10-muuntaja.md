# Science audit: fy10-muuntaja (Muuntajan tutkiminen)

VERDICT: PASS (with minor findings)
CONTENT-HASH: b2a47a0e93d5bdb5 (`python3 scripts/investigations.py hash fy10-muuntaja`, the same at the start and the end)

Scope: `content/fi/tutkimukset/fy10-muuntaja/investigation.json`, `investigation.md`, `teacher.md`; figures checked from the SVG source and `review/shots/fy10-muuntaja-fig-2-390.png`. Recomputed in a scratch script: the scale of the model graph, plus a simple transformer equivalent circuit (magnetizing and core-loss branch, winding resistances, leakage) run over a range of loads to check the claims about direction and load dependence. Also checked numerically that U_rms·I_rms ≥ P holds for a distorted current waveform.

## Critical
None.

## Major
None.

## Minor
1. **The no-overestimate claim has no condition** (B). Files: `investigation.md` l. 58 ("saat arvon, joka ei ole todellista hyötysuhdetta suurempi") and l. 257 ("miksi … hyötysuhde ei voi olla todellista suurempi"). Evidence: S = U₁I₁ ≥ P₁ only makes the systematic bias one-sided. Meter error (l. 213–224) and scatter can still push the computed η above the true value. `teacher.md` l. 150 already treats η > 100 % as a measurement error. The guarantee also needs RMS readings that are right (`teacher.md` l. 140), which the student page never says. Fix: in l. 257 write "… ei tämän systemaattisen virheen vuoksi voi olla todellista suurempi (mittausepävarmuuden rajoissa)". In l. 58 add "mittausepävarmuutta lukuun ottamatta".
2. **The RMS claim has no condition** (B). File: `investigation.md` l. 50 ("Vaihtosuureiden mittari näyttää tehollisen arvon"). Evidence: this holds only for a true-RMS meter, or for an average-responding meter on a sine wave. The no-load magnetizing current is not sinusoidal (`teacher.md` l. 140). Fix: "… näyttää tehollisen arvon (tarkasti true RMS -mittari; tavallinen mittari vain siniaallolle)", or point to the teacher's choice of meter.
3. **"Ei aivan sama" understates the gap at light load** (B/C). File: `investigation.md` l. 58. Evidence: in the model (12 V, N₂/N₁ = 0,5, R_L = 200 Ω), the true η is 0,43 while U₂I₂/(U₁I₁) is 0,17. At R_L = 10 Ω they are 0,91 and 0,88. The text says "ei aivan sama", so Part B's single load could produce a very low η that students blame on losses alone. Fix: "… ero voi olla suuri, kun kuormitus on pieni" (this matches l. 270 and `teacher.md` l. 149).
4. **"Rautasydämen magnetointi" is called a loss** (consistency, dimension 6). File: `investigation.md` l. 270, "(rautasydämen magnetointi)" as the load-independent loss. Evidence: l. 58 says the magnetizing energy returns to the source each cycle. l. 246 names the real core losses (eddy currents and repeated reversal of magnetization). Fix: "(rautasydämen häviöt: pyörrevirrat ja magnetoinnin suunnan kääntäminen)".
5. **What P₂ = U₂I₂ refers to** (C/minor). File: `investigation.md` l. 58, "Kuormitusvastukselle teho on P₂ = U₂I₂". Evidence: in the setup figure U₂ is measured across the secondary terminals, with the ammeter in series before R. U₂I₂ is therefore the secondary's output power, which also includes the ammeter's small burden. That is the right quantity for η. Fix: "Toisiopuolelta saatava teho on P₂ = U₂I₂".

## What held
- The model's definitions (three ideal-transformer conditions, l. 44–46) are right, and the derivation is right: same flux → equal voltage per turn → U₂/U₁ = N₂/N₁. The primary step correctly uses R = 0.
- The model graph is to scale (92 px per unit on both axes, slope exactly 1). The axis choice and the explanations (l. 97, 198) are right.
- The causes of deviation are right (leakage flux, R₁ and R₂ drops; l. 244). So is the voltage drop under resistive load. So are the loss mechanisms (Joule heating, eddy currents, hysteresis), with no "lämmöksi".
- U₁I₁ ≥ P₁ and its direction (it can only lower η) are right, and the difference is largest at small load (checked: S − P falls from 0,75 W to 0,07 W as the load grows). `teacher.md` agrees.
- Uncertainty propagation (sum of relative uncertainties) is right. Half the range is presented as a scatter estimate, as the guardrails require. The steepest/shallowest-line method is right.
- The setup figure shows correct meter placement, and so do the safety texts (no ammeter across a coil, no mains, power off before changes, inductive spike on disconnection). The DC misconception is right.
- The Sovella transfer task (P = UI → smaller current at high voltage) stays at the level of reasoning and within scope.

## Scores
- Dimension 1 (definitions): 4/5. Terms are correct; the RMS definition is right, but the claim about the meter lacks its condition (Minor 2).
- Dimension 6 (internal consistency): 4/5. Theory, hints, report checklist and teacher notes agree on the η bias. Remaining gaps: the absolute wording (Minor 1) and "magnetointi" as a loss (Minor 4).
