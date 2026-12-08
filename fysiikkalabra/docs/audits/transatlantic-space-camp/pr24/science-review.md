# Science review: TSC lesson 2 "Living Beyond Earth", first half (PR 24)

Scope: the blocks listed in the review packet (worlds … sources), the four SVGs in `jaksot/transatlantic/kuvat/` and the screenshots in this folder. The experiment and habitat challenge were not reviewed. All numbers were recomputed in a separate script.

## Major

**M1. Radiation comparison: the Earth value is presented as surface radiation that air and the magnetic field let through (B, a missing condition / causality).**
Quote (block `radiation`): "On Earth, two things protect us: the air above us and Earth's magnetic field. … the Moon's surface gets about $1.4\,\text{mSv/day}$, Mars about $0.64\,\text{mSv/day}$ and Earth only about $0.016\,\text{mSv/day}$." Row label in `compare`: "Radiation dose on the surface".
The figure $0.016\,\text{mSv/day}$ ($5.9\,\text{mSv/a} / 365$) is a Finn's total effective dose. About two thirds of it is indoor radon ($4\,\text{mSv/a}$) and $0.76\,\text{mSv/a}$ is medical. The cosmic-ray part that the air and the magnetic field actually reduce is only about $0.3\,\text{mSv/a} \approx 0.001\,\text{mSv/day}$. The table note says this, but the radiation paragraph sits next to a causal sentence and gives the number without the caveat. A student will conclude that shielding brings $1.4$ down to $0.016$, about 90 times less, when for space radiation the factor is about 1500. The conclusion goes in the right direction, but the mechanism and the size are wrong, and the row label "on the surface" is not true for Earth.
Fix (either one):
- (a) Keep the number and say in the paragraph what it is: "…and a person in Finland gets about $0.016\,\text{mSv/day}$ from all sources together, mostly radon from the ground and medical examinations. Radiation from space is only a small part of that, about $0.001\,\text{mSv/day}$."
- (b) Use the cosmic-ray dose at ground level (about $0.001\,\text{mSv/day}$, STUK) in the table row and the paragraph, and rename the row "Radiation dose from space at the surface".

## Minor

1. **Pressure cannot be lowered: the claim is too firm.** Quote: "engineers do not lower the pressure much, because people need enough oxygen to breathe." Apollo cabins ran at about $34\,\text{kPa}$ of pure oxygen. NASA's planned exploration atmosphere is about $57\,\text{kPa}$ with $34\,\%$ oxygen. What breathing needs is enough oxygen partial pressure. The fire risk at a high oxygen fraction is what stops a much lower total pressure. Fix: "Engineers can lower the pressure only partly: people need enough oxygen, and air with a lot of oxygen burns easily, so a habitat still keeps tens of kilopascals inside."
2. **Figure 4 caption misses "outside".** Quote: "so on the Moon only conduction and radiation are possible." Inside a habitat the air convects, and the next paragraph relies on that. Fix: "…so outside on the Moon only conduction and radiation are possible."
3. **The lunar surface does not exchange heat by radiation alone.** Quote: "the surface heats and cools by radiation." It also conducts heat into the regolith below. Fix: "the surface exchanges heat with space only by radiation."
4. **Gravity does not belong in the "needs" lead.** The `needs` lead says "Every item on this list is something a habitat or a suit has to supply", but a habitat cannot supply gravity. The lead also says "NASA's planning figures for the ISS", and these apply only to air and water. Fix: "Most items on this list…"; "The air and water values are NASA's planning figures for the ISS."
5. **The life-support source is not verified.** The $1.0\,\text{kg}$ CO2 value was taken from a conference paper found in a search summary, not from the cited ECLSS fact sheet. Fix: cite the document that actually gives 0.84 / 1.0 / 2.5 / 3.5–4 (for example NASA's Life Support Baseline Values and Assumptions Document, NASA/TP-2015-218570), or check that the fact sheet contains all four values. The values themselves are standard planning values.
6. **The Chang'e-4 value is cited more firmly than it was read.** The page cites DLR, but $1.4$ ($1.37$) came from a secondary report. DLR's "about $60\,\mu\text{Sv/h}$" gives $1.44\,\text{mSv/day}$, which is consistent. The measurement was made near solar minimum, when cosmic rays are strongest, and Curiosity measured in 2012–13 nearer solar maximum. So part of the Moon–Mars ratio comes from the solar cycle, not from Mars's air. Fix: cite Zhang et al. 2020, *Sci. Adv.* 6, eaaz1334 (it reports $1369\,\mu\text{Sv/day}$), and add "in different years of the Sun's activity cycle" to the note's "different instruments and years".
7. **Mixed dose quantities.** The Moon and Mars values are dose equivalent and the Finnish value is effective dose. This is covered by M1(a) and the existing "indicative only"; no separate fix is needed.
8. **"Spreads the pressure".** Quote (sentence-frame example): "We chose a round roof because it spreads the pressure. This means the wall can be thinner." The pressure is the same; what changes is that a curved wall carries the load as even tension instead of bending. Fix: "…because a curved wall carries the pressure evenly, without bending."
9. **Source line for Mars gravity.** The note says "Values from NASA's planetary fact sheets, rounded", but the current Mars sheet gives $3.73$ (mean) and $3.69\,\text{m/s}^2$ (equatorial), not $3.71$. $3.71$ is the repo's value (P9) and stays. Fix: no change is needed, or add "(gravity: course value)".

## Checked and correct (recomputed)
- **Weights:** $70 \cdot 9.81 = 686.7 \to 687\,\text{N}$, $70 \cdot 3.71 = 259.7 \to 260\,\text{N}$, $70 \cdot 1.62 = 113.4 \to 113\,\text{N}$. The bar lengths in `weight-70kg.svg` are proportional (0.420, 0.420, 0.421 px/N).
- **Force on the wall:** $F = pA = 1.01\times10^5\,\text{N}$, equal to the weight of $10.3\,\text{t}$, so "about $10\,\text{t}$" is correct.
- **Air above one square metre:** Earth $101\,000/9.81 = 1.03\times10^4\,\text{kg}$; Mars $636/3.71 = 171\,\text{kg}$. The constant-g condition is stated.
- **Temperatures:** $95\,\text{K} = -178\,{}^\circ\text{C}$, $390\,\text{K} = 117\,{}^\circ\text{C}$, $288\,\text{K} = 15\,{}^\circ\text{C}$, $214\,\text{K} = -59\,{}^\circ\text{C}$.
- **Pressures:** $3\times10^{-15}\,\text{bar} = 3\times10^{-10}\,\text{Pa}$; $6.36\,\text{mbar} = 636\,\text{Pa}$.
- **Bar shares in the table:** gravity 0.165 and 0.378; pressure 0.0063; dose 0.012 and 0.467 (computed from 1.37). The "$38\,\%$" in the sentence frame is correct.
- **Composition and day lengths:** 78/21 %, 95 % CO2, 0.16 % O2; 24 h, 29.5 d synodic, 24.7 h sol.
- **Figure 1** is to scale: 0.01334, 0.01336 and 0.01333 px/km for radii 6371, 1737 and 3390 km. "About half" (0.53) and "about a quarter" (0.27) are correct.
- **Heat:** $P = kA\Delta T/d$ with its steady-state condition and units is correct. The three mechanisms and the convection loop figure (rising over the hot floor, sinking at the far side) are correct.
- **Certainty labels:** all five are reasonable. Regolith shielding as a "technological possibility, not yet built" matches the literature.
- **Definitions** of weight and mass, pressure and vacuum, and the "not yet known" partial-gravity health statement are correct.

## Verified myself vs not
- **Verified (arithmetic and internal consistency):** every calculation, conversion, share and figure scale above.
- **Checked against my own knowledge, not fetched:** the NSSDC values, Curiosity's $0.64\,\text{mSv/day}$ (Hassler et al. 2014), Zhang et al. 2020's $1369\,\mu\text{Sv/day}$, STUK's breakdown of the $5.9\,\text{mSv/a}$, and the ECLSS planning values.
- **Not verified:** whether the linked ECLSS PDF and the Terveyskylä page contain exactly the cited numbers. No web pages were opened in this review.

VERDICT: FAIL
