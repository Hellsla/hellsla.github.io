# Audit (pedagogy), FY1 Sovella itsenäisesti, full. Hash c1ca060ba10bd4ef

## Findings

### Major
1. **Narrow variety and a thin transfer gap that the tasks do not close.**
   - Both written tasks are ramp-and-rolling-ball investigations (fy1-s1 "Vierivä pallo videolla", fy1-s2 "Kahden kuulan kilpa"). Both are lab contexts with a table.
   - The coverage gap "Mallin valinta ja soveltaminen: ohut näyttö: 2 p Sovella-tehtävissä" is still open (`docs/coverage/FY1.md`). Only two criteria are tagged transfer: s1 b "Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä" and s1 d.
   - Nothing touches SI units and prefixes, the scale of the universe or density (the course goals "aineen rakenne ja maailmankaikkeuden mittasuhteet", "suure ja yksikkö"). The linear model of m = ρV is also absent.
   - Fix: add a third, non-lab task, for example a density/proportionality task from a product label or a news item with a table, where the student chooses the model. Alternatively give s2 a different setting.
2. **Prompts name what the student should discover.**
   - fy1-s1 a: "sovita siihen malli niihin pisteisiin, joihin se sopii" tells the student that only some points fit.
   - Part b then awards a mark for the same point: "Perustelee, miksi nopeus määritetään lattialla otetuista pisteistä". That is the same reasoning marked twice.
   - fy1-s1 d asks "Selitä myös, miksi sovitettu suora ei kulje origon kautta" and so states the surprising fact.
   - fy1-s2 a says "neljä merkittävää puutetta", which fixes the count.
   - Fix: s1 a: "Piirrä kuvaaja ja sovita siihen sopiva malli"; give the fit decision to the student. s1 d: "Arvioi sovitetun suoran vakiotermiä". s2 a: "Arvioi työselostuksen luotettavuutta" with the points for any four valid flaws.

### Minor
3. **s1 c** gives the data's decimal places ("0,1 mm:n tarkkuudella") and the pixel size in the stem, so the 1-pixel estimate is nearly given. That is acceptable but reduces independence. The solution is strong on this.
4. **fy1-s2 b** uses half the range as Δt and compares it with the difference of means. The solution admits the uncertainty of the mean is smaller (≈0,03 s). The conclusion is borderline, since the difference equals that. Fix: state in the task that a cautious estimate is expected, or choose data with a clearer difference.
5. **fy1-s3** ("Arvioi oma raporttisi", 14 p) has a rubric but no solution, mistakes or source material. It is a self-assessment, not an application task. Fix: label it so in the intro, or give it a one-line note on how to use the result.
6. **s2 a** rubric has eight one-point lines ("Ensimmäinen puute nimetty…") that duplicate each other. A single "puute + korjaus" pair line would read more clearly.

Checked: fits (k = 0,7993, intercept −0,160, 7,83 m at 10 s) and s2 means (2,37 / 2,40, Δt 0,08 / 0,07) recompute. The ramp physics is consistent (a ≈ 2 m/s² for 0,4 s gives 0,16 m and 0,8 m/s). The plastic and steel ball masses fit equal-sized solid balls. The common mistakes are real; the point sums are s1 12, s2 15, s3 14.

## Scores
- 2 Conceptual clarity: 4. The solutions explain the intercept, extrapolation and uncertainty clearly, and the ramp/floor story is coherent.
- 3 Pedagogical effectiveness: 3. Prompts hint at what the student should find, and the double mark on the ramp reasoning.
- 4 Exercise quality and variety: 3. Two lab ramp tasks plus a self-assessment; the contexts are alike.
- 5 YO readiness: 3. Source material and several parts are present, but the transfer competency is thin and the tasks are not varied in kind.
- 6 Experimental reasoning: 4. The video-analysis precision, the flawed report and the repeated measurements are authentic; the uncertainty method is simple but explained.
