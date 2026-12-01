# Audit (pedagogy): fy1-5 fi-easy lesson (NOTES.md §12)
Hash audited: 1d7c1d40a93f5836. The physics, activities and structure mirror the English lesson, so its findings carry over (listed first, short). Deterministic checks were not run in the packet.

## Critical
None.

## Major
1. **Direction and velocity not taught, but used** (also in EN). "Tämän luvun esimerkeissä kappale liikkuu positiiviseen suuntaan. Siksi nopeus on positiivinen." The glossary says nopeus is signed and vauhti its magnitude; L2-08 needs a negative slope. Fix: add a short paragraph and a `pysahdy` on a decreasing position.
2. **Experiment 1 cannot refute prediction 1** (sim computes the formula) and **worked-example stage "Järkevyys" holds four ideas**, including a comparison of Sun-distance with Earth-distance. Same fixes as in the EN audit. For S2 readers the long final paragraphs are the hardest part.
3. **Term inconsistency, S2 requirement 2.** The formula is labelled "keskivauhti :: v = Δs/Δt" under the heading "Nopeus kuvaajasta"; the exercises say "keskinopeus" and the text "nopeus". Three words for one quantity, none explained. Fix: one sentence: "Tasaisessa liikkeessä nopeus on sama kuin keskivauhti", and use the same word in L3-04.
4. **Difficult words not explained (S2 requirement 3).** "Mallin arvot kumoavat tämän" opens the feedback of both predictions (about four times); `kumota` is on NOTES §12's own list. Fix: "kumoavat eli osoittavat vääräksi" on first use.

## Minor
- Other unexplained words: "täsmäävät" ("Malli ja havainto täsmäävät siis noin 1 AU:n tarkkuudella"), "kaareutuva", "Tämä houkuttelee", "järkeilemällä", "hallitse", "poikkeaa".
- Awkward sentences: "Se ei ole $20\,\text{m}$:ssä." → "Se ei ole kohdassa $20\,\text{m}$." "Tarkemmin tämä vertailu ei mallia testaa." → "Tätä tarkemmin vertailu ei voi testata mallia."
- The abbreviation "vrk" appears in the example without being introduced ("2922 vuorokautta" then "$2922\,\text{vrk}$"). Fix: "vuorokautta (vrk)".
- `key_concepts`: "matka: Kappaleen kulkema pituus." does not contrast with *paikka*, the chapter's central confusion, and `paikka` is not among the terms. Fix: add paikka ("missä kappale on nollakohtaan nähden") and make matka "kuinka pitkän tien kappale on kulkenut".
- Same minor points as in EN: reversed axes in `kertaus`, decorative light-trails photo, six-fold drill of s₀ ≠ 0, "Katso myös, miten kuvaaja piirtyy" without a question, nested-fraction conversion line.
- Strengths: short sentences, one idea each, the hook explains heliopaussi and AU in place, the criteria are observable.

## Scores
- 2 Conceptual clarity: 4. Clear sentences; velocity gap and the keskivauhti/nopeus inconsistency.
- 3 Pedagogical effectiveness: 3. Same weak prediction and experiment as EN.
- 4 Exercise quality: 4. See the exercise audit.
- 5 YO readiness: 4. Same as EN.
- 6 Experimental reasoning: 3. Same as EN.
