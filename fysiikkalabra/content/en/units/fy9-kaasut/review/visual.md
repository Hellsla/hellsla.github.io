VERDICT: FAIL
CONTENT-HASH: 0d3303789f603fc3

Delta review of the new tasks s10 and s11 only (presentation of the task, hints, model answers, rubrics and common mistakes; the rest of the unit was judged earlier).

## Blocking
- [Major] sovella/solutions.md s11 c Substitution (en preview, 360–1280 px) — the symbol is written `\rho_\text{meri} A` (Finnish subscript) while hint, Principle, Formula and the rest of the English text use `\rho_\text{sea}` — one quantity with two names in the same model answer, and a Finnish word in the English page — change line 841 to `\rho_\text{sea} A &= 1020 \cdot 48\,\text{kg/m} ...`.

## Polish
- [Minor] s10 b/s11 b substitution — numbers substituted without units in places; s11 b `\tfrac` unit differs from the slash form elsewhere.

## Checked
- Preview preview/en/fy9-kaasut.html (decimal point, chapter names, draught/freeboard terminology consistent otherwise) opened with Playwright chromium at 360, 390, 768 and 1280 px (?ratkaisut=1, all hints, model answers and rubrics opened); screenshots of s10 and s11 only, 360 px read in full in strips, 1280 px s10 opening and hints read; no horizontal overflow at any width.
- Seven-step blocks (given, asked, principle, formula, conversions, substitution, answer, reasonableness), aligned formula rows, rubric radios, "Yleisiä virheitä" and "Hyväksytään myös" lists: all render cleanly at 360 px, nothing clipped or cramped, no stray markup, no figure expected.
