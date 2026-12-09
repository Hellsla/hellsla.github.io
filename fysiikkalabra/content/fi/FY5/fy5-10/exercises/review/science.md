VERDICT: FAIL
CONTENT-HASH: 238f75087a4bdf38

## Blocking
- content/fi/FY5/fy5-10/exercises/solutions.md:301 (L2-09 Järkevyys) — A, a wrong physical claim: "eikä se kulkeudu ovenraosta kuten korkea ääni". It is the other way round, and the next chapters teach it. A long wavelength diffracts more strongly round obstacles and through openings, which is why bass is heard through a door and round a corner. — Delete the clause, or replace it: "ja siksi basso kiertää esteet ja kuuluu esimerkiksi oven takaa, kun korkeat äänet vaimenevat."

## Polish
- exercises.json:298 (L2-09, choice $10^{4}\,\text{m}$) — "Aallonpituus ei voi olla tuhansia metrejä huoneessa kuultavalla äänellä" is a weak argument, because the correct 17 m does not fit in a room either. The second half (the unit of $v\cdot f$ is m/s², not m) is the real reason. Keep only that half.

## Checked
- Hash 238f75087a4bdf38 at the start and the end. I judged only L2-09.
- Physics: the wave equation $v = f\lambda$, so $\lambda = v/f$, solved symbolically before the numbers. The speed of sound 343,4 m/s at 20 °C is MAFY's value, and the frequency range 20 Hz–20 kHz is standard.
- Recomputed in one script:
  - $\lambda = 17{,}17\,\text{m}$ (decade $10^1$)
  - extremes 16,6–21,5 m, the same decade
- Distractors recomputed:
  - 20 kHz: $1{,}7\cdot10^{-2}$ m
  - $f/v$: 0,058 ($10^{-1}$)
  - $v f$: 6870 ($10^4$)
  - Each feedback names its error correctly.
- Reasons: exactly one is correct ($\lambda = v/f$). The feedback on the inverted relation, on loudness versus pitch, and on "same speed, same wavelength" is right.
- answers.py asserts match the reference and the extremes.
