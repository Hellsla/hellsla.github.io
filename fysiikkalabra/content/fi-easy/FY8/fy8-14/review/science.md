VERDICT: PASS
CONTENT-HASH: 34d525bb41d97b98

## Blocking

## Polish
- lesson.md:256: "noin $150\,000$-kertainen näkyvän valon fotoniin verrattuna" holds only for the most energetic visible photon (3,3 eV; lesson-answers `visible-max-ratio`). tarkistus-2's check uses a 2 eV photon and gets $2{,}6 \cdot 10^{5}$. Fix: say "violetin valon fotoniin", or use "noin $200\,000$-kertainen" for a typical visible photon, so the two places agree.
- lesson.md:19 (aria-label of rontgen): "Luihin osuvat fotonit pysähtyvät" says bone stops every photon. The picture itself, and the text's $d_{1/2}^\text{luu} = 1{,}1\,\text{cm}$, show that some get through. Fix: "Luu pysäyttää suuren osan fotoneista."
- inquiry.json:371/374 (tarkistus-3 model answer and criterion): "annosnopeus pienenee etäisyyden neliön mukaan" is exact only for a point-like source. Close to the patient's body this is an approximation. Fix: add "likimain" (classed C, not blocking).

## Checked
- Recomputed in one script with my own formulas, all matching: $E_\gamma = m_e c^2 = 8{,}187 \cdot 10^{-14}\,\text{J} = 511\,\text{keV}$; tarkistus-2 $1{,}2355 \cdot 10^{20}\,\text{Hz}$, mistakes $1{,}24 \cdot 10^{17}$ and $7{,}71 \cdot 10^{38}$; siirto $772{,}0\,\text{MBq}$, mistakes 116,6 / 304,8 / 600; worked example $n_\text{A} = 2{,}353$, $n_\text{B} = 4{,}198$, ratio 3,59 (symbolic first, 2 sig. figs justified, real cross-check); pysähdy items 80×, $x = c\Delta t/2 = 6{,}0\,\text{cm}$ (correct side), 1/8; Etsi virhe 0,36·0,15 = 0,054.
- The interpret table against NIST μ/ρ, all matching: $d_{1/2}$ water 1,85/3,37/4,06 cm, cortical bone 0,271/1,147/1,946 cm, 20 cm transmission 0,055/1,6/3,3 %; HVL ratios ≈7 and ≈2; exactly one correct option, distractor feedback right.
- Text magnitudes: Tc-99m 6,3 % left after 24 h; Am-241 loses 1,6 % in 10 a; 25 kGy → 6,0 K in water; TOF 0,3 ns → 4,5 cm; Pb $d_{1/2}$ 0,26 / 3,9 mm (ratio 15); W K-lines ≈59 keV; FDG ≈5,7 mSv; 5 × 0,40 Gy = 2,0 Gy.
- sim.js core (seeded generator, back-projection, centroid tie-break, share within 1 cm) ported to Node. It gives exactly the Python model's koe-1 values: N = 10/20/50/200 → 4,1/1,0/1,0/0 cm, 30/20/30/32 %. ennuste-2 feedback and the johtopäätös model answer quote these correctly.
- koe-1: N is varied while kohde and ilmaisu are locked; adapter params and simState keys virhe and osuus are present; virhe = −1 in singles mode.
- The sim's model box states its limits (no attenuation, scatter, randoms, positron range or TOF; 2D; model values). "Monikymmenkertainen" pitoisuus checks out (peak ≈44×).
- Kontrasti figure is to scale: points at 1,1 / 2,2 / 3,4 cm and the curve end values match $I_0 (1/2)^{d/d_{1/2}}$.
- Predictions 1–3, kertaus and tarkistus-1: exactly one correct option each, and every distractor's feedback names the right mechanism.
- Causality: X-ray production, Z-dependence of photoabsorption, annihilation momentum argument, fractionation rationale, sterilisation by ionisation, the smoke-detector current drop. Säteilylaki principles and the 20 mSv worker limit are right.
- Scope: within FY8 "soveltaminen lääketieteessä ja teknologiassa". Decay law and $E = hf$ are used as the scope notes allow.
