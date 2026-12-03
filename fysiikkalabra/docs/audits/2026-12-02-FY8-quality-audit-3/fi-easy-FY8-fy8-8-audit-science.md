# Quality audit 3 (2026-12-02), science: fi-easy FY8 fy8-8 *Atomiydin ja radioaktiivinen hajoaminen*

Mode: audit (full: lesson and exercise set), round 1. Lesson hash `8809b63ca9adf858` (fi-easy) at start and end,
exercise hash `a85402d6b3269e8c` at start and end. Raw audit report. It is not a gate review.

## What was checked
- I recomputed every exercise answer from the task text with my own formulas: λ = hc/E with the given constants,
  Z/A conservation, and the L2-07 least-squares line with numpy `polyfit`. All 21 numeric answers agree with my
  values within 0.3 % relative. L2-07: k = 0,5978 keV/kanava, b = 1,199 keV, E(1531) = 916,4 keV, residuals
  < 0,53 keV ("alle 1 keV" holds). L2-03: 2,935·10⁵ → 2,93·10⁵. L3-05: the level scheme 351,2 / 820,5 / 1501,4 keV
  is unique given that only one line is missing. L3-06: C = 2505,7 keV, λ = 0,4949 pm.
- Inquiry:
  - Every prediction and choice has exactly one correct option, and every distractor's feedback is right.
  - gammaspektri 2505,7 keV: the mistakes 1332,5 and 159,3 are real slips, and both fall outside the ±0,5 % tolerance.
  - siirto 7 (mistakes 28, 10 and 5).
  - tarkistus-2 8,826 pm (mistake 8826).
  - Worked example λ = 1,874 pm. 500 nm/λ = 2,67·10⁵ ≈ 270 000.
  - Co-60 recoil 0,016 + 0,012 ≈ 0,03 keV, which matches ENSDF 2505,753 − (1173,228 + 1332,492) = 0,033 keV.
- Simulation:
  - The U-238 chain data (15 nuclides, 8 α and 6 β⁻) match NNDC.
  - `simState` gives k, Z, N, A and mode at k = 0 for koe-1, and k is the only varied parameter.
  - The model box states the limits: main branch only, Pa-234m, Bi-209 practically stable, schematic nucleus, no timing.
- Figures:
  - The levels figure is to scale as it says: Co-60 at about 2823 keV is placed correctly too.
  - The nuclide chart's band ends at about N 126, Z 82. Its β⁻/β⁺ sides and the α direction are right.
  - The shifts grid is right: α (−2, −2), β⁻ (+1, −1), β⁺ (−1, +1).
- **Easy version against Finnish:** a token diff of every number in lesson.md, solutions.md and exit-ticket.json
  shows no difference. Every exercise answer, tolerance and data table is identical, and so is the inquiry's
  correct options, numeric answers, mistakes and experiment setup. Simplified sentences, for example rekyyli
  explained and the β text split into short sentences, keep the physics.

## Findings

No Critical or Major findings.

**Minor 1: the significant-figure reason is wrong in two solutions** (`exercises/solutions.md`; inherited unchanged from fi).
- L3-06 Vastaus: "kolme merkitsevää numeroa kuten annetuissa aallonpituuden vakioissa". The constants 6,626, 2,998
  and 1,602 have four figures and the energies five.
- L2-09 Vastaus: "2159 keV … neljä merkitsevää numeroa kuten annetuissa energioissa". The given energies have five
  figures (1332,5, 826,1). The stored answer is 2158,6, and L3-06 keeps 2158,6 for the same level.
- Fix: L3-06 should say "kolme merkitsevää numeroa (talon käytäntö; lähtöarvoissa on neljä)" or give 0,4949 pm.
  L2-09 should answer 2158,6 keV (five figures, as the data).

**Minor 2: the L3-05 uniqueness argument is incomplete** (`solutions.md` L3-05 a).
- The solution rules out only E₂ = 681,3 keV.
- E₂ = 1032,5 keV fits lines 468,9 and 681,3 *exactly* (351,2 + 681,3 = 1501,4 − 468,9). It is wrong only because
  820,5 then has no explanation and two transitions (1032,5 and 1150,2) would be missing.
- A careful student finds this alternative. Fix: add that sentence.

**Minor 3: "verrannollinen" against the intercept** (exercises.json L2-07 text and solution Periaate).
- The text says the channel number "on verrannollinen fotonin energiaan", but the fitted line has b ≈ 1,2 keV.
- Fix (B, an unstated condition): write "riippuu lineaarisesti" or "on likimain verrannollinen".

**Minor 4: two terms for one process** (lesson.md).
- The `kaavat` name is "elektroninsieppaus", while the text and the summary say "elektronisieppaus".
- Fix: use one form, as in glossary/MAFY names (`docs/fy8/kaavanimet.tsv`).

**Minor 5: chains in the reasonableness checks open with a bare number** (solutions L2-09 and L3-06 Järkevyys).
- The aligned rows begin "1332,5 keV \\ &+ …" with no quantity and no `&` on the first row.
- The physics is correct. Fix: "E_C = 1332,5 keV + 1173,2 keV = 2505,7 keV".

## Scores
- 1 Physics accuracy (definitions, models, causality, numbers): 5
- 6 Internal consistency (physics): 4
