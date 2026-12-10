VERDICT: FAIL
CONTENT-HASH: cc82852d01014d0e

## Blocking
- exercises/solutions.md:486 — A (quantitative): the Järkevyys comparison has wrong numbers. A mosquito weighs about $2\,\text{mg}$, not $1\,\text{g}$. A $1\,\text{g}$ body with momentum $10^{-6}\,\text{kg m/s}$ would move at only $1\,\text{mm/s}$. Also, $1{,}2\cdot10^{-27} / 10^{-6} \approx 10^{-21}$, which is not "triljoonasosa" ($10^{-18}$). — Fix: for example "noin $2\,\text{mg}$:n hyttysen liikemäärä nopeudella $0{,}5\,\text{m/s}$ on noin $10^{-6}\,\text{kg m/s}$, joten fotonin liikemäärä on noin $10^{-21}$-osa siitä."

## Polish
- exercises/solutions.md:486 — "valon liikemäärä huomataan vasta yksittäisissä ilmiöissä, kuten Comptonin ilmiössä" is weak as a reason. The lesson also says that light pushes a mirror (radiation pressure is measurable in bulk), and Compton scattering uses X-ray photons with roughly 10⁴ times this momentum. Suggested wording: "huomataan vain herkissä mittauksissa tai suurienergisillä fotoneilla".
- Carried over: the earlier $\tfrac{N}{t}$ / $t$ symbol clash in the single-photon double-slit solution (unchanged).

## Checked
- Delta: only `fy8-4-L1-11` was added. Its kind (model, reasoning) and level 1 (one formula, values given) fit the task.
- Physics: $p = h/\lambda$ in the lesson's notation, inside the FY8 scope (photon momentum).
- Recomputed: $p = 6{,}626\cdot10^{-34}/550\cdot10^{-9} = 1{,}20\cdot10^{-27}\,\text{kg m/s}$. Mantissa below 3, so the decade is $10^{-27}$. The range 500…600 nm gives 1,10…1,33·10⁻²⁷, the same decade.
- Distractors recomputed. λ taken in µm gives $1{,}2\cdot10^{-30}$ (10⁻³⁰). The energy $3{,}61\cdot10^{-19}\,\text{J}$ gives 10⁻¹⁸ by the mantissa ≥ 3 rule. $2{,}25\,\text{eV}/c = 7{,}5\cdot10^{-9}$ gives 10⁻⁸. Each feedback names the right error. Exactly one choice is correct.
- `answers.py` guard `_oom_fy8_4_L1_11` checks the same decades. The script runs and prints the unchanged keys.
- The solution gives the symbolic formula first, then the head estimate and then the precise substitution with units. The unit conversion J s/m → kg m/s is shown.
- `reviews.py hash fy8-4 --exercises` gave cc82852d01014d0e at the start and at the end.
