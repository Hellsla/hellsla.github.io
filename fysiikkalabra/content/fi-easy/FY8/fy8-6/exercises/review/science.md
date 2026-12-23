VERDICT: PASS
CONTENT-HASH: ecb79695644f2261

## Blocking

## Polish
- content/fi-easy/FY8/fy8-6/exercises/solutions.md:474 (L2-09) — "Suoran kaava antaisi … $\tfrac{hc}{eU_\text{k}}$" is still the model's formula, not the fitted line's. This was in my previous report. — Write "Mallin kaava".
- exercises.json (L2-09) — `answer` 517 while the solution now states $\approx 520\,\text{nm}$. Both are inside the 3 % tolerance, but they could agree. — Set the answer to 520 or leave it (no physics effect).

## Checked
- This was a delta review of the L2-06 task text, the L1-04, L1-05 and L2-09 solution lines and the figures.json alt texts.
- L1-04: the red edge of visible light, 700 nm, gives $hc/\lambda = 1{,}77\,\text{eV}$. The "noin 1,8 eV" and the comparison with the band gap (873 nm → 1,42 eV) are right. The new wording fixes the earlier imprecision.
- L1-05: 470 nm gives 2,638 V, about 2,6 V. "Tämän luvun aineistoissa … ero noin 0,1 V" now limits the claim to this chapter's data, which is consistent with the lesson.
- L2-09: $c/f = 2{,}998 \cdot 10^8 / 5{,}8 \cdot 10^{14} = 516{,}9\,\text{nm}$. Two significant figures (520 nm), justified by the read frequency 5,8, is right. 520 is 0,6 % from the answer 517, inside the tolerance of 0,03. The model value at 2,30 V is 539 nm, as the text says. This closes my earlier polish item.
- L2-06: the added sentences in b) (justify by the threshold-voltage definition, not by closeness to the accepted value) and c) (the deviation shows only the size of the error) are correct measurement reasoning and agree with the guardrails. The answer is unchanged: Salla's 6,868 gives +3,65 %.
- The figures.json alt texts are the same content in shorter sentences and make no physics change.
- Content hash ecb79695644f2261 was the same at the start and at the end (`--exercises --lang fi-easy`).
