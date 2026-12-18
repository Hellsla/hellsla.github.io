VERDICT: PASS
CONTENT-HASH: d535df7513a07cfe

## Blocking

(none)

## Polish

- inquiry.json `kertaus` — the retrieval item uses the same -30 to +30 °C and 60 K as the worked example and the hook, so the example's first number is already known; vary the data (e.g. -10 to +25 °C) so the example is not a repeat.
- inquiry.json `pred-1`/`exp-1` — the simulation computes Δl from the formula, so the experiment can confirm proportionality but never refute it (the packet's own caution). The `model` box says this honestly; consider one experiment where something emerges, e.g. a table of "measured" noisy values for a rod to fit, which the `check-2` table partly does.
- inquiry.json `pred-3` Bea's feedback — it says "the Theory summary explains it", but the prediction is revealed only after `theory`; fine, yet the asymmetry (anharmonic) idea is stated once in prose with no figure. A small potential-energy-style sketch beside "Why does a substance expand?" would help the student who must argue it.
- inquiry.json `exp-2` — the optional extra investigation is titled "Extra investigation" while `pred-2` is a stage-level prediction; keep them consistent (prediction also optional, which it is) and make sure the reflect item handles a skipped pred-2 gracefully.
- lesson.md "Thermal expansion of different substances" — one paragraph holds liquids, gases, thermometer, and a cross-reference; split off the gas sentence into its own short paragraph (about 120 words).

## Checked

- Path from the prerequisite (temperature, ΔT in K) to the goal (micro model; solids, liquids, gases; α and γ) is followable; the Miksi question is answered in the reflect item and the example.
- The slot's goals are covered and no more; the water anomaly is brief and tied to check-1.
- Predictions can be argued before evidence; wrong options repair the misconception (particles grow, ratio of Celsius numbers, heat as a substance) and the right options name evidence.
- Simulation (390 px capture): picture, controls and the key readout are visible; usage and assumptions are in closed boxes; model values are named as such; the units and the graph legible.
- The particles figure (390 px) is legible, colour is paired with arrows and labels, "particles the same size" is explicit.
- Worked example has seven stages, one step each, a rounding rule and a reasonableness check; no step is skipped.
- Transfer task (thermometer) has three progressive hints and real common-mistake feedback (cm³ vs mm³, final temperature as ΔT).
- Check 3 (table and calculation) and check 4 (explain) have observable criteria matching the question; the hole-warming figure options each carry one misconception.
- The exit ticket tests the core relation Δl = αl₀ΔT with a new material, and is not a copy of the example.
- Workload is one lesson (core path with four optional items). English reads correctly; units are LaTeX.
