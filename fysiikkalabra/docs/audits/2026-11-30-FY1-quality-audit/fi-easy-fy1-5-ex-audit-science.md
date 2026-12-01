VERDICT: PASS
CONTENT-HASH: 87f70b122b0e9621

Quality audit (science, full) of the Selkeä suomi exercise set, not a gate. Focus: does the simplified text keep the physics of the Finnish source? Hash checked at start and end, unchanged.

## Findings
1. **Minor (source-level, same in fi/en/fi-easy): the significant-figure reason in L3-04 doesn't match the data.** Evidence: the solution gives "$1{,}3\,\text{m/s}$" with two significant figures "kuten lähtötiedoissa", but the table gives positions to three figures ("15.0", "30.0"). The exact model value is 1,333 m/s, and the key 1,3 accepts 1,33 only through the 0,03 tolerance. Fix: answer 1,33 m/s with three figures, or justify two.
2. **Minor (source-level): the L2-05 and L3-04 data are "mitattiin videoanalyysillä" with no `source` and no "esimerkkiaineisto" label.** Fix: label them as example data (guardrail: say whether each number is measured, simulated or calculated).
3. **Minor (source-level, figure): `fy1-5/two-friends` shows the second friend on foot ("pitää kiirettä").** L3-03 says "lähtee ovelta $40\,\text{s}$ myöhemmin pyörällä". Fix: draw a bicycle, or adjust the alt text.

No Critical or Major findings.

## Translation fidelity (evidence)
- A script counted every number in exercises.json and solutions.md in fi and fi-easy. The counts match exactly.
- All 22 tasks keep the same answer, unit, tolerance, correct option (L1-06, L2-08), option figures and data rows.
- Every solution keeps the Finnish step headings in the same order, at 0.97–1.04 × the Finnish length.
- The split sentences keep every condition: "Se on sama, vaikka mitattava aika olisi pitkä tai lyhyt" (L2-07, constant timing uncertainty), "Valon kulkuaika on hyvin pieni, joten se jätetään huomiotta" (L2-04), "Äänen nopeus ei muutu" (L1-09), and "Kävelijä liikkuu tasaisesti samaan suuntaan myös kuvaajan ulkopuolella" (L1-03).
- The L3-05 reasoning is intact: rises 3,0 cm, advances 0,10 cm, "nopeus olisi ääretön".
- The added gloss "MAFY-taulukko on koulun fysiikan taulukkokirja" (L1-09) doesn't change the task.

## Recomputed (one script, own formulas)
L1: 110 m, 8,0 m/s, 60 s, 45 m, 3,5 m/s, 9,6 m, 2,5 m/s, 2,96 km. L2: 210 m, 450 s, 2,4 km, 1,7 km, 18,04 m (least squares), 17 m, 8,0 m. L3: 3498,8 vrk, 41,58 h, 90 m, 1,333 m/s, 300 m/s. All match the keys within tolerance.

## Scores
- **1 Physics and mathematical correctness: 4.** Every answer recomputes and the translation is exact. The one flaw is the minor rounding reason in L3-04.
- **6 Experimental reasoning and data analysis (physics): 4.** The set covers fitting with extrapolation labelled a model value, a timing-uncertainty design and piecewise modelling. The data are not labelled as example data.
