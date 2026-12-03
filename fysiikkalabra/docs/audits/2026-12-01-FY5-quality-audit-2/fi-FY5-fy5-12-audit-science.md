VERDICT: PASS
CONTENT-HASH: 46abba073849234b

## Blocking

## Polish
- lesson.md:153 — "Vesi on levossa kokonaisina viivoina" says exact rest, while the pysähdy, glossary and summary say "lähes levossa". — Write "lähes levossa" here too. (Minor)
- lesson.md:244, 271 — "Jokainen jaksollinen signaali" and "lähes kanttiaalto" for three terms are generous. — This suits the level (C). Optionally write "kanttiaallon kaltainen". (Minor)
- lesson.md:233 — "Jokaista lukua n … vastaa yksi viiva" holds only while the matkaero is below d. The next sentences give the limit. — Optionally add "kunhan matkaero on alle d". (Minor)

## Checked
- I recomputed every number in one script with my own model, A_P = 2A|cos(πΔs/λ)|. Koe 1 gives Δs = 0; 0,97; 2,00; 3,02; 3,99 cm and A_P = 2,0; 0,09; 2,0; 0,06; 2,0 mm. Koe 2 gives ratios 2, 1, 0,5 → 2,0, 2,0, 0 mm. The worked example gives 0,500 m, 1,25 m and 2,5. Siirto gives 1000 Hz, with mistakes of 2000 Hz and 32,9 Hz. Tarkistus 2 gives 4,0 mm, and kertaus 0,68 m. All agree with lesson-answers.py.
- sim.js implements the stated model, and A_P comes from the sampled sum. The nodal hyperbolas have the sources as foci. Limits are stated.
- Koe-1 locks d and λ and varies x. Koe-2 locks d and x (Δs = 2,0 cm) and varies λ. simState gives ds, ratio, AP and f.
- Each choice has exactly one correct option, and the distractor feedback is correct physics.
- The conditions for in-phase sources of the same frequency are stated wherever the formulas are used. Full cancellation needs equal amplitudes, and the text says so.
- The kuvio figure is to scale (d = 2λ, hyperbolas at Δs = 0, λ, λ/2, 3λ/2). In the ehdot figure, the sum doubles or vanishes. In the fourier figure, the bars are 1 : 0,33 : 0,20 and the periods 1 : 3 : 5. The ripple picture is consistent with d ≈ 3λ.
- Energy is redistributed, not destroyed. The pulses pass through each other unchanged.
- The exit ticket, tarkistus-3 and johtopäätös model answers match the theory.
- Scope: everything matches the slot's täsmennys, and Fourier is optional.

## Scores
- Dimension 1 (physics correctness): 5. I found no errors, and every number checks.
- Dimension 6 (physics consistency): 4. There is one rest vs "lähes levossa" wording mismatch.
- Findings: all three are Minor, and none is Critical or Major.
