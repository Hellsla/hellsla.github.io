VERDICT: PASS
CONTENT-HASH: 5eec88c89274a4e0
SCOPE: delta teacher-figure,wording from c087781b5404ae31 base ac80190

## Blocking

## Polish
- lesson.md:239 — "Ydinreaktiossa protonien ja neutronien lukumäärät eivät muutu (fissio, fuusio, alfahajoaminen)" can be read as a general claim about every nuclear reaction, which beta decay (lines 289–296, summary line 360) contradicts. Say it about this reaction: "Tarkastellaan ydinreaktiota, jossa protonien ja neutronien lukumäärät eivät muutu (esimerkiksi fissio, alfahajoaminen)."
- lesson.md:236, 239, 348 — the parenthetical lists fusion without a qualifier, but the Sun's p–p fusion turns protons into neutrons (beta plus). Here that is a fair simplification (C) because the rule is stated as a condition. Adding "esimerkiksi" before the list would avoid making the list sound exhaustive or universal.
- (carried) assets/sims/fy8/fy8-10/sim.js:88 — the pointer swings toward the heavier pan. A pointer fixed below the pivot swings toward the lighter side.
- (carried) lesson.md "noin 0,8 % … kuten ytimillä yleensä" holds from carbon upward, not for H-2 or Li-7.

## Checked
- The diff is wording only. No number, symbol, figure or simulation changed (scope: teacher-figure, wording).
- The added condition is physically right. When Z and N are both unchanged, Q = ΣE_B(products) − ΣE_B(reactants) holds exactly with atomic masses: the Z·m_H and N·m_n terms and the electrons cancel. This closes the round-1 B finding at lines 236, 239 and 348.
- In the pysähdy, the 1805 − 1800 = 5 MeV release and the mass decrease of 5 MeV/c² still follow from the stated condition.
- Consistency: the summary at line 359 limits the rule to fusion and fission. Tarkistus line 345 states "nukleonien määrä säilyy". The beta-decay section treats Z-changing decays separately with Q(β∓) from atomic masses. None of these contradicts the new text.
- The causal explanation is unchanged: binding energy is released when the nucleus forms, so a nucleus is lighter than its parts.
- I ran the content hash at the start and the end, and it was the same both times (5eec88c89274a4e0).
