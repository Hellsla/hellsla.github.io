VERDICT: PASS
CONTENT-HASH: bcbf31cece891992

## Blocking

## Polish
- lesson.md:57: "at most $4761$ molecules, or about $4.8 \cdot 10^{3}$". The bound 4761 is right, but its two-figure form 4.8·10³ is larger than the bound. The data (6.0·10⁴ eV) has two figures, and the house rule rounds an at-most value down. Write "at most about $4.7 \cdot 10^{3}$", or keep only 4761 (the same applies to the Finnish line 57).
- lesson.md:156: "part stays as the kinetic energy of the released electrons, which is spent only later on further ionisations and excitations". The ion pairs those electrons make later are already counted in $W$, so they do not explain why $W$ is larger than the ionisation energy. The excess goes to excitations and to electrons too slow to ionise, and it ends as internal energy. Suggested wording: "…and part goes to released electrons that are finally too slow to ionise".

## Checked
- Hash bcbf31cece891992 was the same at the start and at the end.
- Recomputed: 6.0·10⁴/12.6 = 4761.9, so 4761 is the right integer bound; exit ticket (1/2)^(11/5.5) = 0.25, so one quarter gets through.
- Exit ticket physics: an alpha particle is heavy and doubly charged and ionises densely. Its range in air is a few cm (about 4 cm at 5.5 MeV). Gamma attenuation by a constant fraction per layer means no finite thickness stops all of it. This agrees with the theory and the glossary.
- inquiry.json:64: background mean 4 and P(N ≥ 9) ≈ 2 %. "Of the order of background, very small next to 535" is fair, and the sim's T = 0 for alpha supports it. This settles my earlier polish item.
- lesson.md:297: the claim is now limited to conventional sterilisation and X-ray imaging below about 10 MeV. Co-60 (1.17/1.33 MeV) and diagnostic X-rays are far below the (γ,n) thresholds of common elements (about 7–19 MeV), and 10 MeV matches the usual limit for irradiating with electrons. This settles my earlier polish item.
- Caption: "with a calibration, converts their number into a dose rate" is correct for a GM-based meter.
- lesson.md:205: with a wide beam, scattered photons that still reach the counter (build-up) make transmission higher than the narrow-beam equation, and the gap grows with thickness and beam width. This is correct.
- The exit ticket stays consistent with the theory's half-value thickness of lead (5.5 mm at 662 keV) and with the "two half-value thicknesses leave a quarter" misconception paragraph.
