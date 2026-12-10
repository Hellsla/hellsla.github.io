VERDICT: PASS
CONTENT-HASH: 3024f111d56b6577
SCOPE: delta added-exercise from 196d7db3114314b7 base 80871a5bf658

## Blocking

## Polish
- exercises/solutions.md:486 — "valon liikemäärä huomataan vasta yksittäisissä ilmiöissä, kuten Comptonin ilmiössä" is a weak reason. Radiation pressure on a mirror can be measured in bulk, and Compton scattering uses X-ray photons with about 10⁴ times this momentum. — Suggested: "huomataan vain herkissä mittauksissa tai suurienergisillä fotoneilla".
- Carried over: the $\tfrac{N}{t}$ / $t$ symbol clash in the single-photon double-slit solution, which is unchanged.

## Checked
- Round 3 delta: only `fy8-4-L1-11` was added. The round-2 Blocking item (the Järkevyys comparison) is fixed.
- Recomputed the new comparison: a $2\,\text{mg}$ mosquito at $1\,\text{m/s}$ has $p = 2\cdot10^{-6}\,\text{kg m/s}$, a realistic mass and speed. The ratio $1{,}20\cdot10^{-27}/2\cdot10^{-6} = 6\cdot10^{-22}$, which is about $10^{-21}$ as an order of magnitude.
- $p = h/\lambda = 1{,}20\cdot10^{-27}\,\text{kg m/s}$. The range 500…600 nm gives 1,10…1,33·10⁻²⁷, the same decade. This is inside the FY8 scope and uses the lesson's notation.
- Distractors recomputed. λ in µm gives 1,2·10⁻³⁰, $E = 3{,}61\cdot10^{-19}\,\text{J}$ gives the decade 10⁻¹⁸, and $2{,}25\,\text{eV}/c = 7{,}5\cdot10^{-9}$. Each feedback names the right error, and exactly one choice is correct.
- `answers.py` runs, and its guard `_oom_fy8_4_L1_11` checks the same decades.
- The solution gives the symbolic formula first, then the head estimate, then the substitution with units and the J s/m → kg m/s conversion.
- `reviews.py hash fy8-4 --exercises` gave 3024f111d56b6577 at the start and at the end.
