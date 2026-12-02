VERDICT: PASS
CONTENT-HASH: bf9d8cb844f7a5a2 (start) / bf9d8cb844f7a5a2 (end)

Quality audit, pedagogy, fy8-12 (lesson and exercise set). Evidence is the packet text. No captures were listed ("none yet"), so figure legibility and phone layout are not judged here. Numbers below were recomputed.

## Critical
None.

## Major

**M1. The investigation does not reach the hook's first half (why alpha is harmful inside the body).**
File: inquiry.json (activities `ennuste-1..2`, `koe-1..3`, `simulaatio`). Evidence: hook "Miksi helposti pysähtyvä alfasäteily on haitallista elimistön sisällä". The simulation and all three experiments vary only the source, the material and the thickness, so they measure stopping and attenuation. Ionisation density, E/W and biological damage appear only in the theory text, in `tarkistus-1`, and in the optional `pohdi`.
Fix: add a short Tutki step on ionisation density, for example the sim shows the ion pairs per mm along each track (alpha about 3,9·10³ per mm, recomputed from 5,49 MeV, 34 eV and 4,1 cm), and ask the student to compare. Or make the `pohdi` item core. Otherwise the goal "biologiset vaikutukset fysikaalisten vaikutusten kautta" is only read, never acted on.

**M2. Exit ticket tests a side point, not the core idea.**
File: exit-ticket.json. Evidence: q2 "Lääkintätarvikkeet steriloidaan gammasäteilyllä. Muuttuvatko ne radioaktiivisiksi?". The answer also adds new content (external gamma exposure). Nothing asks about penetration or attenuation, which is the lesson's main content and the thing the formula section teaches.
Fix: replace q2 with a short attenuation question, for example "Kolme puoliintumispaksuutta: kuinka suuri osa läpäisee?". Keep the misconception in the closed "Yleinen virhekäsitys".

**M3. Level 3 is not demanding in places, and levels 1 and 2 are overloaded in others (`exercises.json`).**
- L3-03: "Kuinka monta kertaa suurempi on ionisaatioenergia kuin yhden tämän säteilyn fotonin energia?" is one E=hf substitution and a ratio. L2-08 part b asks the same calculation (3,5 GHz, 14,5 µeV; recomputed). Level 3 is not justified.
- L1-09 asks for five attenuation calculations and a ranking (I recomputed: 17,7 %, 11,9 %, 8,7 %, 6,25 %, 3,3 %; the order matches the key). That is level 2 or 3 workload.
- L1-05 needs eV→J conversion and λ=hc/E (98,4 nm, recomputed). L1-07 needs s→min. Both are level 2.
- L2-08 has four parts (a–d) and only b is checked. Part d ("Mitä näyttöä tarvittaisiin", classify the claim) is level 3 reasoning.
Fix: move L1-05 and L1-07 to level 2, L1-09 to level 2. Make L3-03 a real level 3 task, such as designing an argument about microwave oven power versus ionisation (multi-part). Split L2-08 or move it to level 3. Keep the level 1 count at five or more.

## Minor

**m1. `lesson.md`, first pysahdy item.** Evidence: "$n = 60000/12,6 = 4762$, ja enintään-arvo pyöristetään alas ... $4{,}7 \cdot 10^{3}$". 4761,9 rounds to 4762, so "rounded down" is inconsistent. Worse, it gives an upper bound that the very next section contradicts: W≈34 eV, because excitation and electron kinetic energy are lost too. Fix: ask "enintään" with the answer 4761 (floor), and add "todellisuudessa noin 34 eV per pari, katso seuraava kappale". Or move the item after the W paragraph.

**m2. Same figure `fy8-12/tuntematon` is used in `tarkistus-2`, L2-09 and L3-07, always with d½ = 12 mm read first.** Three tasks practise the same graph reading. Fix: use a second dataset (another material) for L2-09, or let L3-07 use a different curve.

**m3. L2-06 and L3-04 (and L2-03/L3-02) are near-duplicates in kind:** a table, subtract background, compute d½, average. The only difference is that L2-06 gives the formula. Fix: make L3-04 a graph on semilog axes, or ask the student to choose the method.

**m4. `lesson.md`, "Fotonin kolme vuorovaikutusta aineessa".** The energy-range paragraph (0,03, 0,5, 5, 25 MeV) is dense and has no student action in the inquiry. Pair production is a topic of the standard model chapter. Fix: shorten to the table and one sentence; keep the numbers for L3-06.

**m5. `lesson.md`, section "Läpäisykyky".** "Mitä tiheämmin säteily ionisoi, sitä nopeammin se luovuttaa energiansa ... Siksi ... gammasäteilyllä suurin läpäisykyky" treats gamma like a particle losing energy gradually. Gamma is only said to have no range afterwards. Fix: add "gamma ei menetä energiaansa vähitellen vaan poistuu säteestä yksittäisessä vuorovaikutuksessa" here, not only in a later section.

**m6. `exercises.json` L3-06 data table:** the E column shows "0.05", "0.1" with a decimal point. Finnish text uses a decimal comma. Fix: "0,05", "0,1" (the table is displayed text, not JSON data).

**m7. `inquiry.json` `ennuste-2`:** the prompt itself says "päästää läpi puolet" per layer, so the prediction is close to retrieval of the decay law (stated in `prior`), and the distractor "Ei mitään" is weak. The experiment can still refute the options (net 586→328→171, recomputed). Fix: ask for the dose rate behind 3 layers, or ask the student to predict the shape of the curve before it is shown.

**m8. Solutions markdown (L1-05, L3-01)** contain `$$` blocks with blank lines inside the display math. The packet reports the latex check as ok, so this is not shown to fail. Check the render in the visual review.

## Checked, no finding
- Recomputed and matching the key: example 23,77 mm → 24 mm; siirto 5,57 % → 5,6 %; L1-01 18,9 %; L1-04 7,7 %; L2-02 0,81 %; L2-03 5,34 mm; L2-04 70,9 mm; L2-06 mean 5,50 mm; L2-05 4,5 %; L3-01 482; L3-02 35 mm; L3-04 mean 11,99 ≈ 12,0 mm; L3-05 R = 16,4 /s, 3,0 kBq; L3-06 3,978 MeV; L3-07 67,7 → 68 mm; L2-09 141 min⁻¹.
- Ennuste-1 feedback quotes sim values consistent with the model description, and the experiments can refute each wrong option.
- Experiments vary one variable, lock the rest, and the explanation criteria are observable; the model values are called "mallin arvoiksi".
- Feedback is gated on commitment. The hook states the paradox without answering it.
- The worked example has seven stages with a symbolic derivation before substitution.
- Exercise count 9/9/7 exceeds the minimum 5/4/3. Choice distractors carry misconception feedback.
- The Finnish text is clear; units are in LaTeX; glossary terms are used consistently (puoliintumispaksuus, läpäisykyky, GM-putki).

## Scores
(Standard dimensions 2–6; 1–5)
- 2 Conceptual clarity: 4. The model is clear and the misconceptions are met (no kantama for gamma, two layers). Weak points are m1 and m5.
- 3 Pedagogical effectiveness: 3. The prediction→experiment cycle is good for attenuation, but M1 leaves the hook's biology half unexperienced, and M2 leaves the exit ticket off target.
- 4 Exercise quality and variety: 3. Good variety (data, graph, source material, ordering, concept), all keys correct; M3, m2 and m3 on level calibration and repetition.
- 5 YO readiness: 4. Data tables, graph reading, the log form, uncertainty (√N) and source critique are present; no point-based task at level 3 for the biology half.
- 6 Experimental reasoning and data analysis: 4. Controlled variables, background subtraction, statistical scatter and the model/measurement distinction are present; the sim's all-detect model is stated openly. Lacks repeated-measure comparison inside the inquiry (only L2-05).
