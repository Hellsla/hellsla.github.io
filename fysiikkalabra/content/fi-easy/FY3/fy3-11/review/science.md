VERDICT: PASS
CONTENT-HASH: c1813096f85915f1

## Blocking

## Polish
- lessons/FY3/fy3-11/lesson-answers.py — computes only check-c2. The other inquiry numbers (pred-1 300 J, exp-1 400 J, exp-2 650/550/100 J, suunnittele 800 MW, siirto 22,5 MW, check-2 450 J) are not computed there, though CLAUDE.md says this file computes the inquiry's numbers — add them (all of them are correct, see Checked).
- lesson.md "Kaava" — $W$ stands for three things: work done by the gas ($p\,\Delta V$), work done on the gas in $\Delta U = Q + W$, and the engine's net work $Q_1 - Q_2$. The text says this each time ("Huomaa …"), so it is not an error, but a subscript such as $W_\text{k}$ (the glossary uses Wₖ) would make it clearer.
- lesson.md "Lämpövoimakone toistaa liikettään": "Simulaatio näyttää vain, miksi lämpöä $Q_2$ ei voi välttää" — the sim shows this for one piston cycle, not in general. The sentence before it ("Kokemus osoittaa …") carries the general law, so this is class C. A softer "näyttää esimerkin" would be more exact.

## Checked
- All numbers recomputed in one script with my own model ($U = \tfrac32 pV$, 1 kPa·l = 1 J). These agree: the quick check 1,0 kJ; the worked example 38,0 %, 88,0 %, 310 MW and 60 MW; kertaus 250 J; pred-1 300 J and every distractor (200, 500, 300 000 J); exp-1 ΔV = 2,00 l, W = 400 J, ΔU = 600 J, and the 600 J mistake (p·V_final) with its feedback; Etsi virhe 360 J; the planning task 2000, 1250 and 800 MW, the pump's 60 MW, and the 941 and 667 mistakes; siirto 22,5 and 2,57; check-2 450 J; exit ticket 100 J and 18/42 kW; check-c2 2,0 kWh, ε = 3.
- Simulation: `phaseAt` matches the lesson's model. A: Q₂ = Q, W = 0. B: isochoric cooling $\tfrac32V_2(p_1-p_2)$, isobaric return $\tfrac52p_2\Delta V$, isochoric reheating $\tfrac32V_1(p_1-p_2)$, so Q₁ − Q₂ = (p₁ − p₂)ΔV, and Q = 500 J gives 650/550/100 J, η ≈ 15 %. η appears only after a finished cycle. The model box states its limits (frictionless and massless piston, no air above it, no heat lost elsewhere).
- Experiments: exp-1 varies Qin with the return mode locked, and simState gives dV and dU. exp-2 locks Qin and p₂, varies only the return mode, and simState gives Q1, Q2, W and eta.
- pred-2: exactly one correct option (Bea). Each distractor's feedback uses the right model values. The exp-2 area question is correct (net work 100 J) and so is the hatched-area explanation.
- Energy-flow figures: 60 = 24 + 36 (η = 40 %) and 60 = 20 + 40 (ε = 3), consistent with the arrow widths in the captures.
- Guardrails: heat pump has a lämpökerroin, not a hyötysuhde; CHP keeps electrical and total efficiency apart (electrical efficiency falls) with the right mechanism (higher condensing temperature); a resistance heater is ≈100 %; no "lämmöksi".
- Scope: the cycle is treated qualitatively (B 321), the Carnot idea qualitatively, no cycle calculations; $\tfrac32nR\Delta T$ appears only in the closed calc box.
- ε formula name "lämpöpumpun suorituskyky" is the MAFY name (docs/fy3/kaavanimet.tsv).
- Plant values plausible: condensing plant 40 %, nuclear 35 %, car 30 %, CHP 85–90 %.
- Hash same at start and end.
