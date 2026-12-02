VERDICT: PASS
CONTENT-HASH: 229381d4bc0ac843

## Blocking

## Polish
- inquiry.json tarkistus-1 (correct option) — "Ääni on siis juuri ja juuri kuultavissa" holds near 1000 Hz only. The feedback says so, and the lesson says the threshold depends on frequency. Optional: add "noin 1000 Hz:n taajuudella" to the option itself.
- lesson.md Esimerkki, Järkevyys — "tyypillisesti vain noin 1 %" fits a cone loudspeaker. Horn-loaded PA towers reach several per cent. "noin 1–10 %" would still give "satoja watteja" and leaves no doubtful number.
- sim.js picture — r is drawn from the cabinet's front face, but the model treats the speakers as a point. This is a fair simplification (C) at the drawn scale. "Mallin oletukset" could add one sentence: "r mitataan kaiuttimesta".

## Checked
- I recomputed every lesson and inquiry number in one script with my own formulas, and they all agree with lesson-answers.py: koe 1 (96,0/90,0/84,0/77,9 dB; 3,98/0,995/0,249/0,0622 mW/m²), koe 2 (90,0/93,0/96,0/100,0 dB), the graph (P = 4π mW: 90,0/84,0/78,0/71,9 dB), the worked example (3,98·10⁻³ W/m², 5,00 W), 80+80 → 83,0 dB, 70+60 → 70,4 dB and 1,1·10⁻⁵ W/m², siirto 0,969 dB (mistakes 3,01 and 1,76), virhe (3,16·10⁻⁶ W/m²; 6,5·I₀ → 8,1 dB), tarkistus-2 = 100, exit 1,0·10⁻⁴ W/m² and 84,8 dB.
- Supporting claims: 1 dB ≈ factor 1,26 ("noin neljänneksellä"); 180 − 90 dB = 10⁹; −6 dB ≈ 2^(−0,6) ≈ 0,66 of the perceived loudness ("kolmanneksen hiljaisempi"); +20 dB ≈ 4× the perceived loudness.
- Conditions are stated wherever a law is used: a point source radiating evenly, no reflections and no absorption. Intensities add only for independent sources, and the lesson says coherent sources interfere instead. The text separates sound pressure level from intensity level, and A-weighting from unweighted levels, and says they agree only in free propagation.
- Predictions: each has exactly one correct option. Every distractor's feedback gives the right mechanism and the model values the sim shows.
- Experiments: koe-1 locks P and N and varies r. koe-2 locks P and r and varies N. Their initial state (50 mW, 1, 2,0 m) matches the adapter's reset. simState gives ImW and L, and r = 1, 2, 4, 8 m are reachable on the 0,5 m slider.
- sim.js uses I = NP/(4πr²) and L = 10 lg(I/I₀) with I₀ = 10⁻¹². The speed select changes only the arcs' phase. The graph's 40–124 dB clamp is never reached in the slider ranges (53–109 dB). The calc box says the vertical axis starts at 40 dB.
- Figures: the kuvaaja points sit on its 3,05 px/dB scale. The summa bars are to scale (100/200 px; 160/166 px). In kartio, A, 4A and 9A follow from doubling and tripling the side. The asteikko powers of ten match the levels.
- Error-spotting item, the explain model answers (johtopäätös, tarkistus-3) and their criteria agree with the theory and the summary. Scope: the intensity level is in FY5's central contents.
- Hash 229381d4bc0ac843 at the start and at the end.
