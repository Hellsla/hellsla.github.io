VERDICT: PASS
CONTENT-HASH: b819b1887ab7e7d5

## Blocking

## Polish
- lesson.md:395: "many ways to split" does not justify three significant figures. Cite the precision of $931.5\,\tfrac{\text{MeV}}{c^2}$ and of the mass difference.
- inquiry.json `simulaatio.model` and `johtopaatos.model`: "about a ten-thousandth of a second" is the upper end of a light-water reactor's prompt-neutron lifetime ($10^{-5}$ to $10^{-4}\,\text{s}$). Write "less than a ten-thousandth of a second" (C as it stands).
- lesson.md:244: density raises the rate of fusions, not the joining of a single pair. Only tunnelling helps a pair join. Suggested wording: "tunnelling lets nuclei join at a lower speed, and the great density makes collisions frequent".

## Checked
- The review was triggered by a sim.js change. The diff since my last pass (git) touches only graphics: gradients, the vessel shadow, the flash glow, neutron shading and a halo round the current generation. `chain()`, the RNG, P_f, P_rod = 0.0032 s, the fate coding and `simState` are unchanged. The halo marks the current N, and the picture does not mislead. In the screenshot at s = 30 %, k = 0.96 and F = 370 of 1000 (expected 384 ± 15).
- Independent Node reimplementation of the chain: experiment 1 gives 39 387, 934 and 7 at k = 1.20, 1.00 and 0.80; experiment 2 gives 1000, 1437, 1987 and 3264. These agree with the prediction feedback, the conclusion's model answer and sim-spec. P_f + P_rod = 0.48 at s = 100 %, so the probabilities stay valid.
- One Python script with my own formulas gave these numbers. Worked example: Δm = 0.1860220 u, Q = 173.28 MeV, a 0.079 % mass change. D–T: 17.59 MeV, 3.52 MeV per nucleon against 0.85 for fission (×4.2, "about four"). 1 g of U-235: 2.56·10²¹ nuclei, 82.1 GJ, 2.83 t of coal. Hook: 11 900 t of coal a day. Pysähdy answers: 640 and 47 MeV. Find the error: −766 MeV. Siirto: 1.773·10²⁰ s⁻¹, with mistakes 1.77·10⁶ and 0.156. Prediction 2: 3243 and 176 generations. Cs/Sr: 1/1000 in about 300 a. All agree.
- Experiments 1 and 2 each lock g or s together with the series and vary only one parameter. The measured keys k, N and model are in `simState`.
- Predictions, Find the error and tarkistus-1 each have exactly one correct option, and every distractor's feedback is right. Tarkistus-2 (7.6 to 8.5 MeV gives about 210 MeV) and its mistakes are unchanged and right.
- The theory, the summary, the exit ticket and the sim boxes agree with each other. The reactor, fusion, Finland and Onkalo content is as in my previous pass.
