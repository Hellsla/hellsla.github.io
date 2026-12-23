VERDICT: PASS
CONTENT-HASH: a3fbd401e5e138c8

## Blocking

## Polish
- inquiry.json:115 (`simulaatio` howto) — says the energy bars are "On the right (on a phone, below)", but the wide layout draws them in a band above the ramp — write "Above the ramp (on a phone, below it)"; sim-spec.md:1 says "oikealla" too.
- inquiry.json:490 (`siirto` solution), Reasonableness — with 3 m storeys, 9.8 m is just above the floor of the fourth storey, not "about the third storey" — write "a fall from a height of about three storeys".

## Checked
- Sim change: the grey bar's name now comes from the language file; the English page shows E_mech in the bar and in the readout. The packet's copy of sim.js predates this and differs from the file only in label strings; model, energies, `simState` and adapter are identical.
- Sim run in the browser on the English page, eight settings, against my own step-by-step integration: h_max 0.051/0.204/0.459 m (1, 2, 3 m/s); 0.459 m and 3.0 m/s on both ramps; with friction 0.378 m, 2.41 m/s, 2.91 J; E_k0 2.25/4.5/9.0 J for the three masses; the largest case (2.0 kg, 4.0 m/s) 0.815 m and 16 J fits both scales.
- Experiments 1–4: each varies one parameter and locks the others; every measured key is present at the end of the run.
- Recomputed: hook 0.459/1.83 m; retrieval 0.46 m and distractors 0.92/0.31/0.15; traffic 1.96; book 8.83/3.92/4.91 J; worked example 4896 + 16 677 = 21 573 J, 22 kJ; find the error 648 000 and 50 000 J; transfer 9.83 m (mistakes 127.4, 19.66); check 2 0.50 kg (0.25, 2.0); exit ticket factor 0.5.
- Derivation of ½mv² from h = v²/(2g) is sound on a frictionless ramp; the near-Earth condition for mgh is stated.
- Figures: ramppi heights 1 : 4 and arrows 1 : 2; hero 3/4 h at v/2; E_k(v) and pallo-ek curves pass through the stated points; zero-level heights and energies to scale.
- Choice items: exactly one correct option each; every distractor is wrong and its feedback gives the right reason.
- Conservative force, friction (internal energy, no potential energy), zero level and conservation of mechanical energy agree across theory, summary, feedback, model answers and exit ticket.
- Hash the same at the start and the end.
