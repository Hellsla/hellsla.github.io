VERDICT: PASS
CONTENT-HASH: bb6171d249f8f4a6

## Blocking


## Polish
- content/fi/FY7/fy7-8/lesson.md:161 — "noin $1{,}73$-kertaisen tehon kaksijohtimiseen malliin verrattuna" compares with $P = UI$, which has no $\cos\varphi$; the comparison holds when the two-conductor power is taken as $UI\cos\varphi$ (or with $\cos\varphi = 1$). This is a fair simplification (C) and leaves no wrong picture. Optional: "kaksijohtimiseen malliin $P = UI\cos\varphi$ verrattuna".

## Checked
- $P = \sqrt{3}\,UI\cos\varphi$ is the right active power of a balanced three-phase system, with $U$ the line-to-line voltage (pääjännite) and $I$ the phase-conductor current. The symbols and units are named, and the condition "tasaisesti kuormitettu" is stated (B satisfied).
- "Tehokerroin on yksi, kun virta ja jännite ovat samanvaiheiset" is correct. $\sqrt{3} \approx 1{,}73$ was recomputed (one example: $400\,\text{kV} \cdot 1\,\text{kA} \cdot \sqrt{3} \approx 693\,\text{MW}$).
- Causality is unchanged: a high transmission voltage means a smaller current and smaller losses for the same power. The two-conductor model $P = UI$ is still declared as the model for the chapter's calculations.
- Summary line 220 agrees with lines 157–161 (pääjännite, the same formula).
- Consistency with inquiry.json: the sim model box (line 108) still calls the real grid three-phase with the same dependence of the loss on current. Every √2 in inquiry.json is the effective value from the previous chapter and is unrelated to this change. The grid figure's alt text (single-line drawing of three-phase lines) is consistent.
- Scope: transmission belongs to the FY7 central content "muuntaja ja energian siirto sähkövirran avulla". The formula is given as context, with no calculation required, and no later-course physics is added.
- This change resolves my previous Polish item: the exercise set's three-phase task and its "pääjännite" are now supported by the theory.
- Hash bb6171d249f8f4a6 at start and end.
