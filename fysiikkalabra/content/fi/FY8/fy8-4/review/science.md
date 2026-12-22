VERDICT: PASS
CONTENT-HASH: 0433d72bfeb7b63c

## Blocking

## Polish
- lesson.md:193, inquiry.json:62, :246, :249 — "kuulamallissa osuus pysyisi samana kuin yhden raon kanssa" holds only when the two one-slit patterns lie on top of each other, which is true when the slit spacing is much smaller than the width of the one-slit pattern. That is exact in the sim, where both are centred at x = 0, and nearly true in a real experiment (C). If you want, add "(rakojen kuviot ovat lähes päällekkäin)" once in the lesson text.
- inquiry.json:260 — "Comptonin mittaukset noudattivat niitä": Compton also saw an unshifted line at every angle (scattering from bound electrons). The table shows only the shifted line, so you could write "siirtynyt viiva noudatti niitä". This is not wrong at this level.
- inquiry.json:361 (siirto Järkevyys) — "kiihtyy kuukausien aikana suureen nopeuteen" is vague. For a probe of a few kilograms, 0,29 mN gives about 10² m/s per month. A number would make the check a real one.

## Checked
- Recomputed every number in one script with my own formulas: worked example hf = 3,138·10⁻¹⁹ J, N/t = 3,19·10⁵ 1/s, d = 941 m, 0,0013 photons in the apparatus, 1 mW → 3·10¹⁵ 1/s, damping about 10¹⁰. Momentum 1,33·10⁻²⁷ and 9,32·10⁻²⁴ kg·m/s, ratio 7,0·10³. The Compton table with λ_C = 2,426 pm matches at all five angles. virhe 1,27·10⁻²⁷. tarkistus-2 gives 794,9 eV (θ ≈ 89°, physically possible), E₀ = 20,7 keV, transfer 3,8 %. siirto 290,5 µN; its mistakes 145,3, 9,08 and 2,905·10⁻⁴ are right. Exit ticket 1,56. pysähdy √N gives 7 % and 2 %. Everything agrees with lesson-answers.py.
- Sim model: integrating cos²·sinc² continuously over ±12 mm gives the window shares 4,27 % (one slit), 0,27 % (two slits) and 8,5 % (centre). That fits the seeded 43/1000 and 3/1000 quoted in ennuste-1, ennuste-2 and johtopaatos.
- koe-1 changes only raot and koe-2 changes only reitti. Every change resets to seed 12345, so the quoted counts can be reproduced. simState gives N, n and osuus.
- sim.js follows the stated model: path measurement or one slit uses only the envelope, both slits use cos²·sinc². The model box states the limits: same scale for photons and electrons, enlarged slits, ideal path detector, one quantum at a time, the wave not a measurable quantity.
- In the patterns figure, x₀ sits on a two-slit minimum, the two-slit peak is twice the one-slit peak (same N), and the measured-path panel equals the one-slit panel.
- In the Ennuste 2 option figures, the wide peak is correct and the fringes, two lines and dimmed fringes are clearly wrong.
- The Compton figure: the momentum triangle p = p′ + pₑ has the directions consistent with the motion, and it says "ei mittakaavassa".
- Each prediction and check has exactly one correct option, and every distractor's feedback is right.
- Four photon models, no rest mass, p = E/c = h/λ with units: definitions are consistent with the glossary, and de Broglie is not taught, as the scope requires.
- Significant figures follow the limiting datum: P (2), A (2), Δλ (2).
