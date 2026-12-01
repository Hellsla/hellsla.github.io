VERDICT: PASS
CONTENT-HASH: da8aab373eba413c

## Blocking

## Polish
- lesson.md:78 (electron-microscope caption): "thanks to the wave nature of electrons it shows much smaller details than light can". This gets the cause wrong. Wave nature is what limits resolution (light has it too). The gain comes from the very short wavelength of fast electrons. Fix: "because the electron waves in the beam have a much shorter wavelength than light". This is qualitative, so the de Broglie formula stays out of scope.
- lesson.md:193 (Common misconception): "in the bullet model the share n : N … would stay the same as with one slit". This holds only because the one-slit patterns of the two close slits practically coincide on the screen. The sim and figure 3 assume this too. The parenthesis about the source's rate mixes in a second way of comparing (same time instead of same total) and confuses the point. Fix: replace the parenthesis with "(the two slits are so close that their one-slit patterns practically coincide)". The same wording could go in ennuste-1's first feedback and the johtopaatos model answer.
- lesson.md:120 / figures.py:134 (Compton figure): the label $\overline{p} = \dfrac{h}{\lambda}$ sets a vector equal to a scalar. Fix: label the arrow $\overline{p}$ and write the magnitude $p = \tfrac{h}{\lambda}$ separately, or just $\overline{p}$.

## Checked
- Worked example, my own script: $hf = 3.138\cdot10^{-19}$ J, $N/t = 3.19\cdot10^5$ 1/s, $d = 941$ m, $0.0013$ photons in 1.2 m, 1 mW laser $3.2\cdot10^{15}$ 1/s, dimming factor $10^{10}$. Solved symbolically first; two significant figures justified by the power.
- Formula section: $p = E/c = h/\lambda$, units, 500 nm → $1.33\cdot10^{-27}$, 0.0711 nm → $9.32\cdot10^{-24}$, ratio 7032 ("about 7000"). The pysähdy statistics are right ($\sqrt{200}$, $\sqrt{2000}$: 7 % and 2 %).
- Compton table from $\Delta\lambda = \tfrac{h}{m_ec}(1-\cos\theta)$: 0.0711/0.0718/0.0735/0.0752/0.0760 nm all match. Every option's feedback in compton-data is right, with exactly one correct option.
- tarkistus-2: 794.9 eV; the J mistake and the $hc/\Delta\lambda$ mistake (516 700 eV) recomputed; 2 s.f. justified by $\Delta\lambda$ correctly. $\Delta\lambda$ fits a scattering angle of about 89°, so the data are physically possible.
- siirto: $F = 2IA/c = 290.5\,\mu$N; the absorbed (145.3), no-area (9.08) and newton mistake values are right; the 30 mg reasonableness check is right.
- virhe: $1.27\cdot10^{-36}$ vs $1.27\cdot10^{-27}$; each distractor is really wrong, and its feedback says why correctly.
- Simulation run in Playwright with the seed reset: photons left/right 43/1000 (4.3 %), both 3/1000 (0.3 %); electrons both 3, path measured 43. These match every number in ennuste-1, ennuste-2 and johtopaatos. simState gives N, n and osuus. koe-1 varies only raot, koe-2 only reitti; the rest is locked.
- The sim implements $\cos^2\cdot\mathrm{sinc}^2$ as the calc box says, with a dark fringe at ±1.0 mm. Its limits (same scale for photons and electrons, enlarged slits, ideal path measurement, model values) are stated in the model box.
- Scope: no de Broglie wavelength. Covers the four photon models, the Compton effect and single-quantum double slits, as the slot requires. The hook (Tonomura 1989) is accurate.
- Consistency: the theory, summary, learn goals, kertaus, tarkistus-1/3, exit ticket (700 : 450 ≈ 1.6) and the Compton figure's momentum triangle ($\overline{p} = \overline{p}' + \overline{p}_e$, directions match the "after" picture) all agree.
