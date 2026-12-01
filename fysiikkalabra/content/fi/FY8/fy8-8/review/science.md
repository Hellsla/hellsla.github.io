VERDICT: PASS
CONTENT-HASH: 048c15375d56ceaf
SCOPE: delta teacher-figure,wording from 8b072e1e47e3d6e1 base ecb138f

## Blocking

## Polish
- lesson.md:108 — the formula label is still "elektroninsieppaus", while the text and the summary say "elektronisieppaus". Use one form, the MAFY name from kaavanimet.tsv (carried over from round 1).
- inquiry.json siirto solution, Järkevyys — "jotka kumpikin kasvattavat" refers to four decays. Write "kukin" (carried over).
- lessons/FY8/fy8-8/lesson-answers.py:33-34 — `kert` (hydrogen 3 → 2) belongs to a retrieval item that no longer exists. Delete it (carried over).

## Checked
- Diff (lesson.md:278, Tiivistelmä): the bullet now names the cause correctly. The nuclear energy is quantised, so a photon carries only a level difference and the spectrum consists of lines. This was the round 1 point.
- The bullet matches the theory at lesson.md:130 (quantised levels, photon energy = level difference, so a line spectrum). It also matches the glossary entry "gammasäteily" and the Co-60 transfer solution's Periaate.
- The magnitude "kymmeniä tai satoja keV tai MeV" is unchanged and correct: Am-241 59,5 keV, Tc-99m 140,5 keV, Cs-137 661,7 keV, Co-60 1,17 and 1,33 MeV. It still fits the "kymmeniä kiloelektronivoltteja tai enemmän" at lesson.md:130.
- $E_\gamma = E_\text{y} - E_\text{a}$ keeps the same symbols and the same sign as before, and the photon energy is positive.
- The diff changes no number, no symbol and nothing of inquiry.json, the simulation or the figures. The figure category is teacher-approved, so the round 1 recomputations still stand: Cs-137 1,874 pm, Co-60 2505,7 keV, U-235 → Pb-207 by 7 α + 4 β⁻.
- The content hash was 048c15375d56ceaf at both the start and the end.
