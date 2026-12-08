# Science review, round 2: TSC lesson 2 "Living Beyond Earth", first half (PR 24)

Scope: the blocks in the round-2 packet (worlds … sources) and the four SVGs in `jaksot/transatlantic/kuvat/`. I recomputed every number in one script.

## Round-1 findings
- **M1 resolved.** The radiation paragraph now says the Earth figure is "from all sources, mostly radon … and medical examinations", and that "the dose from space at the ground is only a small part of it". The row label is "Radiation dose" and the Earth cell says "(all sources)". No wrong shielding factor is suggested any more.
- **Minors 1–4 and 8 resolved.** The pressure sentence now says "tens of kilopascals". The Fig. 4 caption says "outside on the Moon". The text says "exchanges heat with space only by radiation". The lead says "Most items…". The round-roof example now reads "a curved wall carries the pressure evenly, without bending".
- **Minor 5 partly resolved:** the CO2 value was removed, but see N1.
- **Minor 6 resolved.** The note now mentions the solar cycle, and Zhang et al. 2020 is cited. My memory of that paper agrees with the page: 1369 µSv/day.
- **Minor 7:** covered, as planned.
- **Minor 9 resolved** ("Gravity of Mars: the course value").

## New findings

**N1 (Minor). The source given for oxygen does not contain an oxygen value.**
- Quote: "NASA: Environmental Control and Life Support System fact sheet (oxygen)". I fetched that PDF (g-281237_eclss_0.pdf). It gives no oxygen mass. It says "Each astronaut needs about a gallon of water per day for consumption, food preparations and hygiene" (3.8 L) and "drink a half gallon".
- The OCHMO-TB-002 brief, which I also fetched, does give oxygen: "Resting oxygen consumption - 0.771 kg/person/day", and 1.083 kg/day with exercise. It also gives "Minimum 2.5 L/day per crewmember" for water.
- So "about 0.8 kg" is correct, but it is attributed to the wrong document.
- Fix: relabel the links as "ECLSS fact sheet (water, about a gallon a day)" and "OCHMO-TB-002 (oxygen and drinking water)". The 3.5–4 L total agrees with the fact sheet's gallon.

**N2 (Minor, A). The fire-risk sentence says the air burns.**
- Quote: "air rich in oxygen burns easily". The air is not the fuel. Materials catch fire and burn faster in oxygen-rich air.
- Fix: "…and in air rich in oxygen things catch fire easily, so a habitat still keeps tens of kilopascals inside."

## New content checked, correct
- **Go further:** $101\,000/9.81 = 1.03\cdot10^4\,\text{kg}$ and $636/3.71 = 171\,\text{kg}$. The constant-g condition is stated. Linking shielding to the mass of air in the column is sound physics.
- **Certainty table:** all five labels fit.
- **Life-support card:** the values are now consistent with the fetched NASA documents.
- **`heat-transfer.svg`:**
  - Conduction runs hot → wall → cold, and the arrow points toward cold.
  - In the convection panel, air rises from the heated floor on the left and sinks on the right. The loop is consistent with the labels.
  - Radiation runs from the hot body to the cold one, across empty space.
  - Small point, not a finding: the radiation waves have no arrowhead. The hot/cold labels carry the direction.
- **`three-worlds.svg`:** to scale (0.01334, 0.01336 and 0.01333 px/km).
- **`weight-70kg.svg`:** bars are proportional (0.420, 0.420 and 0.421 px/N).
- **`habitat-pressure.svg`:** the arrows point radially outward, perpendicular to the dome.
- **Unchanged numbers recomputed:**
  - weights 687, 260 and 113 N
  - $F \approx 1.0\cdot10^5\,\text{N}$, about $10.3\,\text{t}$
  - temperatures −178, 117, 15 and −59 °C
  - bar shares 0.165, 0.378, 0.0063, 0.012 and 0.467

## Verified from a source vs from memory
- **Fetched (December 2026):** the NASA ECLSS fact sheet PDF and the OCHMO-TB-002 PDF.
- **Could not reach:** Terveyskylä and DLR (fetch failed).
- **From memory:** the NSSDC values, Curiosity RAD 0.64 mSv/day, Chang'e-4 1369 µSv/day and the STUK breakdown. All of them agree with the page.

VERDICT: PASS
