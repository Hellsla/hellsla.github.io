VERDICT: PASS
CONTENT-HASH: a070c20fd656fc34

## Blocking

## Polish
- lesson.md:107 — "sand … gets many times hotter with the same energy" can read as a ratio of temperatures — write "its temperature rises many times as much".
- lesson.md:103 — "Experiments show that the quantity of heat … is directly proportional" holds while $c$ is about constant over the range (C, fine at this level) — optionally "within everyday temperature ranges".

## Checked
- Definitions: heat as energy in transfer, internal energy, $c$, $C = cm$, thermal equilibrium, calorimeter. They agree with the prerequisite chapter (kertaus: $\Delta U = Q$ when no work is done). The condition that the phase does not change is stated at the formula, in the summary and in the worked example.
- Signs: $Q$ and $\Delta T$ are negative on cooling, and the balance equation uses positive heats on both sides. The derivation of the weighted mean is correct, and so is the claim that the plain mean holds only for equal heat capacities.
- I recomputed every number in one script: prediction 1 (26.8 °C / 44.0 °C, 8.5 kJ / 30 kJ, 838 J/K and 160 J/K), prediction 2 (40.0, 55.0, 63.1 °C), the worked example (5656.5 J, 374.6 J/(kg·K); 24.6 °C gives 383; a copper object gives 24.6 °C; $C_\text{m} \approx 75$ J/K), the misconception (35 °C; water vs iron ×9.3), find-the-error (wrong 6.6 °C, kelvin route also 6.6 °C, right 30.0 °C), siirto (29.09 kg; mistakes 220 and 21.3), check 3 (890.6; mistakes 768 and 501; 134 J/K, ratio 6.3), checks 1 and 2 (4500 vs 838 J/K; 35 °C, 65 °C) and the exit ticket (419 kJ; ×9.3). All match.
- Significant figures: the worked example gives 2 s.f. because the 4.5 K difference limits it, siirto gives 2 s.f. because of the 8.0 K difference, and check 3 gives 3 s.f. because of the 11.0 K difference. Each choice is justified correctly. All answers are inside the tolerance.
- Each prediction has exactly one correct option. Every distractor's feedback names the right physics with model values. Find-the-error has one correct option, and its kelvin-conversion feedback is correct (the shift of 273.15 passes straight to the result).
- Simulation: `Teq`, `Q` and `QW` implement $c_1m_1(T_1-T)=c_2m_2(T-T_2)$, and $Q = QW$. The 1280 px capture shows the default state (Cu 0.20 kg at 100 °C, 0.30 kg of water at 20 °C): 24.6 °C, 5.80 kJ, 4.6 K and 75.4 K, which matches the worked example's "try it in the simulation". The exponential approach is labelled as illustration only, the speed control changes only the pace, and the model box states insulation, no container heat capacity and no phase change.
- Experiments: koe-1 locks mW, TW0, mB and TB0 and varies only cB (option values "800" and "4190" exist). koe-2 locks all but mB, and the slider range 0.05–1.00 kg covers 0.20, 0.50 and 0.80 kg. `simState` exposes Teq and CB. The koe-1 capture shows 26.8 °C for sand.
- The conclusion and lake explain model answers agree with the theory. The conclusion calls its numbers model values and states the no-loss assumption.
- Figures: water vs sand with the same Q has ΔT about ×5 (800/4190 = 0.19). The bar chart values match the table. The calorimeter figure's numbers match the worked example and the figure is labelled "not to scale".
- Scope: inside FY3 "aineen lämpeneminen ja jäähtyminen" and the calorimetric measurement. Nothing comes from later courses.
