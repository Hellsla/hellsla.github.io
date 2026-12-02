VERDICT: PASS
CONTENT-HASH: 51f04ef63f391426

## Blocking

## Polish
- lesson.md:271, 276 — the Yleinen virhekäsitys and the Tiivistelmä still say "elektronisieppauksessa", while the text and the formula label at lines 106 and 108 now say "elektroninsieppaus". Use one form throughout.
- inquiry.json siirto solution, Järkevyys — "jotka kumpikin kasvattavat" still refers to four decays. Write "kukin" (carried over).
- lessons/FY8/fy8-8/lesson-answers.py:33-34 — `kert` (hydrogen 3 → 2) still belongs to a retrieval item that no longer exists. Delete it (carried over).

## Checked
- ennuste-1: the prompt now names only "heliumydin" and no longer tells the composition, so the prediction tests it. The correct option (Z = 90, A = 234) and all three distractor feedbacks still state the 2 p + 2 n content themselves, so nothing depends on the removed clause.
- koe-1 "k = 14": the sim's CHAIN has 15 entries, k 0–14. My script checks every step against its mode (α: ΔZ = −2, ΔA = −4; β⁻: ΔZ = +1, ΔA = 0). It finds 8 α and 6 β⁻, ending at stable Pb-206 (k = 14), which matches the johtopaatos model answer.
- johtopaatos: the criteria now ask for ΔN (−2 for α, −1 for β⁻), and the model answer gives it. The new gamma criterion (daughter left excited, photon energy = level difference, Z and A unchanged) matches the model answer, the glossary entry "gammasäteily" and the theory's E_γ = E_y − E_a. The criterion asks only what the new prompt question asks.
- Pa-234 "metastabiiliin viritystilaansa": correct. Th-234 β⁻ feeds mainly Pa-234m (73,9 keV, about 1,2 min), and that state decays almost entirely by β⁻ to U-234.
- Gamma spectrum text: it says the figure is schematic (energies measured, shape and height drawn), and the figure matches that (fig-2 capture; the low-energy continuum ends near 1050 keV). Calling the continuum "ilmaisimen tausta" is a fair level-C simplification of the Compton continuum.
- Gamma solution: "Muita vahvoja piikkejä ei ole … lähes aina" is right, because Co-60 has very weak extra lines (for example 826 keV, at about 0,008 %). "Kaksi kapeaa piikkiä eikä jatkuvaa jakaumaa → erilliset tasot" gives the right cause, and the hydrogen analogy fits the slot's täsmennys. The answer recomputes to 1173,2 + 1332,5 = 2505,7 keV.
- lesson.md:106: the text now says "elektroninsieppaus" like the formula label. "tyttärytimen" → "tytärytimen" is spelling only, and no number changed.
- Recomputed in one script: chain counts, Co-60 sum.
- The content hash was 51f04ef63f391426 at the start and at the end.
