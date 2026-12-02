VERDICT: FAIL
CONTENT-HASH: afa411dcc776f0f4

Audit (science, full), 2026-11-30. Not a gate report; science.md is untouched.

## Blocking
- **Major (B, internal consistency on a lesson goal)** lesson.md:147. The same paragraph says "Kokonaisluvun loppunollat ovat epäselviä: Kuun keskietäisyydestä $384\,400\,\text{km}$ ei näe, onko tarkkuus sata, kymmenen vai yksi kilometri" and then "mitatun tai nimellisarvon loppunollat ovat merkitseviä". The Moon's mean distance is a measured value, so under the book's own rule its zeros count. The exercise solution fy1-2-L1-02 says something else again: it calls the value "tarkka arvo". A student cannot tell which rule applies. Fix: keep the general ambiguity, then state the book's convention for this value (for example "tämän kirjan tehtävissä mitatun arvon loppunollat luetaan merkitseviksi, ellei toisin sanota"), or use a non-measured example for the ambiguity.

## Polish
- **Minor (consistency between chapters)** inquiry.json:190 (voyager-malli, correct option). The feedback says "Malli antaa helmikuulle 2026 … noin $142{,}5\,\text{AU}$", but fy1-5 gives $142{,}6\,\text{AU}$ for 15.2.2026. My recomputation gives 142,44–142,67 AU across February. Fix: name the date in both chapters (15.2.2026: $142{,}6\,\text{AU}$).
- **Minor (definition, glossary)** The glossary entry *astronominen yksikkö* reads "Maan ja Auringon keskimääräinen etäisyys, 1 AU = …". The lesson correctly calls it a "sovittu pituusyksikkö, joka vastaa likimain" that distance. Fix: adopt the lesson's wording in the glossary.
- **Minor (scope note vs source)** The FY1 scope note gives a heliopause crossing at "119,7 AU" and a model value of about 143 AU for February 2026. The lesson, sim.js and answers.py use 119,0 AU (Burlaga et al. 2019), which gives 142,6 AU. The lesson is internally right. Fix: correct the note in curriculum.json so that later edits do not reintroduce 119,7.

## Checked
- One script recomputes every number: 1 AU = 499 s = 8,32 min; Neptune 4,50·10⁹ km and 4,17 h; light travels 7,2 AU/h and 1212 AU/week; 63 240 AU per light year; 33,4 s, 334 s and 3340 s; Voyager table 119,0/131,9/144,9/157,8 AU and 16,5/18,3/20,1/21,9 h; 1.1.2026 gives 142,2 AU and 19,7 h; ratio 142; transfer task 3,236 AU/a (mistake value 3236); Mercury 3,22 min; Saturn 79 min. All match.
- The Sun's pull slows the probe by 0,08 km/s over 2018–2026 (numerical integration), which supports "noin 0,1 km/s".
- sim.js implements d = d₀ + v(t − t₀), 1 px = 3474 km and the Sun at 401 px. The pace setting changes only the animation rate. simState holds n, dAU, tLight, pvm, vAU and vTh, so koe-1 isolates n and koe-2 isolates the date.
- The model box states its limits: values measured from the Sun, a difference of at most 8 min to the Earth, the planets drawn on one line.
- Every prediction, check and error item has exactly one correct option, and every distractor's feedback is right.
- Significant-figure feedback (0,0250 m has three; 4,50·10⁹ km) is correct.

## Scores
- 1 Physics and mathematical correctness: **3**. All numbers are right, but the significant-figure rule is inconsistent within the theory and with an exercise solution (B).
- 6 Experimental reasoning and data analysis: **4**. Model values are labelled and sourced, and the comparison with JPL states its about 1 AU limit honestly. No measured data are analysed in the chapter.
