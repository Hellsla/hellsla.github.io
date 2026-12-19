VERDICT: PASS
CONTENT-HASH: bd18c63cd35a864b

## Blocking

## Polish
- assets/sims/fy5/fy5-15/sim.js:1006 — the cabinet is drawn about 2,5 m wide on the picture's distance scale (23,5 px/m), and r is measured from its front. The model treats the speakers as a point source (C). A smaller cabinet, or "r mitataan kaiuttimesta" in "Mallin oletukset", would fit the model better.
- lesson.md Esimerkki, Järkevyys — "tyypillisesti vain noin 1 %" fits cone loudspeakers. Horn PA towers reach several per cent, and "noin 1–10 %" still gives "satoja watteja".
- inquiry.json tarkistus-2 solution — the rounding reason "erotus 20 dB on kokonaisluku" is weak. "Tasot on annettu kokonaisina desibeleinä" would be clearer.

## Checked
- Definitions (I = P/A for a perpendicular surface; I0 is a reference near the hearing threshold, not silence; dB(A) and sound pressure level vs intensity level, with the free-field condition stated) agree with the glossary.
- Model conditions are stated wherever the model is used: point source, no reflection, no absorption. Intensities of independent sources add, and coherent sources are excluded.
- I recomputed everything with my own formulas. Example: 3,98·10⁻³ W/m² and 5,00 W. Sums: 70,4 dB and 83,0 dB. Experiment 1: 96,0/90,0/84,0/77,9 dB and 3,98/0,995/0,249/0,062 mW/m². Experiment 2: 90,0/93,0/96,0/100,0 dB. Transfer task: 0,969 dB, mistakes 3,01 and 1,76 dB. virhe: 3,16·10⁻⁶ W/m², and 6,5·10⁻¹² W/m² gives 8,1 dB. tarkistus-2: 100. Exit ticket: 1,0·10⁻⁴ W/m² and 84,8 dB. lesson-answers.py agrees.
- The L(r) graph's pixels match P = 4π mW (90,0/84,0/78,0/71,9 dB), so it really is to scale. The summa figure is to scale, the level scale's decades are right, and kartio is labelled as not to scale.
- Sim: I = NP/(4πr²) with mW converted, L and ImW are right, and simState gives the measured keys. The adapter locks the right pair in both experiments. The graph's window (40–124 dB) covers the sim's range (53–109 dB).
- Each choice item (both predictions, kertaus, virhe, tarkistus-1) has exactly one correct option. Every distractor is wrong, and its feedback is correct.
- Perception claims (+10 dB ≈ twice as loud, −6 dB ≈ one third quieter) are consistent.
- Scope is within "äänen intensiteettitaso".
- Hash was the same at the start and at the end.
