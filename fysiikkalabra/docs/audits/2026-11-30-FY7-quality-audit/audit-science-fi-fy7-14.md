VERDICT: PASS
CONTENT-HASH: 56fc8534c241136f

## Blocking

## Polish
- lesson.md (Miksi kalvo on värikäs; Esimerkki; tarkistus-2) — Minor, internal consistency across chapters. Here visible light is "noin 400–700 nm", while the chapter *Sähkömagneettinen säteily ja mustan kappaleen spektri* gives 380–750 nm in its text, table and figure. The tasks define their own range, so no answer is wrong. The theory sentence could still match the earlier chapter: "noin 380–750 nm; tehtävissä käytetään väliä 400–700 nm".

## Checked
- I recomputed every value in one script. The reflectance uses my own multiple-beam (Airy) sum, not the lesson's closed formula:
  - Bare glass gives 4,258 %. The quarter-wave MgF₂ layer is 99,64 nm and gives 1,260 % (1,260 % also at 100 nm). The 199 nm layer gives 4,258 %.
  - The coating graph's edges are 2,21 % at 400 nm and 1,60 % at 700 nm, which matches the aria-label's "noin 2,2 / 1,6". 
  - Soap film at 550 nm: R = 0 / 0,743 / 3,812 / 7,711 / 4,598 / 0,000 % at d = 0 / 20 / 50 / 103 / 150 / 207 nm.
  - koe-3 at d = 200 nm: R = 5,83 % at 400 nm, 0 at 532 nm, 3,77 % at 700 nm. These are the model answer's numbers.
- The text and inquiry numbers check out:
  - 550 nm : 1,33 = 413,5 nm.
  - A 5 µm film gives 14 constructive wavelengths.
  - Worked example: 2nd = 1010,8 nm, then 2021,6 / 673,9 / 404,3 / 288,8 nm, and 505,4 nm destructive.
  - Pysähdy: 665 nm.
  - √1,52 = 1,233.
  - kertaus: 975 : 650 = 1,5.
  - koe-1 question: 103,38 nm, with mistakes 206,77 and 137,5.
  - siirto: oil on water, one inversion, k = 1, 204,08 nm. Its mistakes 300, 102,04 and 408,16 each come with correct feedback, and the soap comparison 225,6 nm is right.
  - tarkistus-2: 443,3 nm, with mistakes 1330, 665 and 266.
- The inversion counts are right everywhere: soap film in air 1, oil on water 1, MgF₂ on glass 2, water on glass 2 (check-1). The conditions swap correctly with the number of inversions, and they are stated for normal incidence.
- The sim implements r = (n_a − n_b)/(n_a + n_b) and the exact single-layer R. It states its assumptions: no dispersion, no absorption, no back surface of the glass, oblique rays drawn only so they can be told apart. koe-1, koe-2 and koe-3 each lock what they should (tilanne with λ or d) and vary one parameter. q and R are in simState.
- Every choice item has exactly one correct option. The virhe distractors and their feedback are physically right.
- Causality is right. The thin black film is explained by the inversion with no path difference. The anti-reflection coating redistributes light into transmission and does not absorb it. The figures (reflections, phase, bands, graph) agree with the text.
- The scope is the FY7 slot: thin films at normal incidence, qualitative plus simple calculations.

## Scores
- Dimension 1 (physics accuracy): 5/5. Every number matches an independent multiple-beam calculation, and the inversion logic is right throughout.
- Dimension 6, physics consistency: 5/5. The theory, the inquiry, the sim, the summary and the exit ticket agree. There is only a small cross-chapter difference in the visible-light range.
- Findings: Critical 0, Major 0, Minor 1 (visible range 400–700 vs 380–750).
