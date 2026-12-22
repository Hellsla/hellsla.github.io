VERDICT: PASS
CONTENT-HASH: 5693bba3c03cd8c5
SCOPE: delta added-exercise from e2c8ce659288c7b2 base 16be6589b711

## Blocking

## Polish
- solutions.md:301 (L2-09 Järkevyys) — "ja siksi sitä ei saa pienestä kaiuttimesta" overstates it: small speakers and headphones do produce 20 Hz, only weakly, because a source much smaller than the wavelength radiates it poorly. — "ja siksi pieni kaiutin tuottaa sitä heikosti".
- exercises.json (L2-09, choice $10^{4}\,\text{m}$) — the first sentence ("ei voi olla tuhansia metrejä huoneessa kuultavalla äänellä") is still a weak argument, because the correct 17 m does not fit in a room either. The unit argument (the product $vf$ has the unit m/s², not m) is the real reason. Keep only that half.

## Checked
- Hash 5693bba3c03cd8c5 at the start and the end. I judged only the added L2-09.
- The earlier blocking item is fixed. The Järkevyys now says correctly that a long wavelength diffracts round obstacles, so bass is heard through a door.
- Physics: $v = f\lambda$, solved for $\lambda = v/f$ before the numbers. 343,4 m/s at 20 °C is MAFY's value, and 20 Hz–20 kHz is the standard range. The task fits the course's central content on sound.
- Recomputed in one script (decade rule: mantissa < 3 rounds down):
  - $\lambda = 17{,}17$ m → $10^1$
  - the mental estimate 300/20 = 15 m → $10^1$
  - the extremes 16,6 m and 21,5 m → $10^1$
- Distractors recomputed:
  - 20 kHz: 0,0172 m → $10^{-2}$
  - $f/v$ = 0,058 → $10^{-1}$
  - $vf$ = 6868 → $10^{4}$
  - Each feedback names its error and its number correctly.
- Exactly one choice and exactly one reason are correct. The feedback on the other three reasons is right physics, including that the wavelengths 17 m and 1,7 cm both follow from the same speed.
- answers.py runs: the L2-09 asserts hold, and it adds no numeric key, which is right for a multiple-choice task.
- The solution is complete: given, principle, symbols, conversions, estimate, exact value, answer and a real sensitivity check.
