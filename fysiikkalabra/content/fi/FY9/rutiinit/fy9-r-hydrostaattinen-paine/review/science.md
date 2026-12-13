VERDICT: PASS
CONTENT-HASH: 06c31daf122af260

## Blocking
None.

## Polish
- hp-kpa / bensiini: "Neste on tankin pohjalla syvyydellä $h$ pinnasta" is clearer as "Tankin pohja on syvyydellä $h$ bensiinin pinnasta".
- hp-kpa step 7: "Paine on pieni … koska syvyys on pieni". This holds for 1–35 kPa, but in the 4 m oil tank 35 kPa is a third of air pressure. "pienempi kuin ilmanpaine" would be safer.
- hp-vesi / meri: depths up to 90 m are technical diving. Possible, but 5–40 m is more typical for a "sukeltaja".

## Checked
- `rutiini-hash` was the same at the start and the end: 06c31daf122af260.
- All 14 tests recomputed ($\rho g h/10^{3}$; $\rho\cdot10^{3} g h/10^{3}$; $p\cdot10^{3}/(\rho\cdot10^{3}g)$): all agree (15,7; 1,41; 35,3; 2,24; 19,6; 10,8; 909; 123; 50,0; 10,2; 5,10; 89,1; 25,5; 19,1).
- All 900 rows and all error values recomputed: 0 mismatches. Error ratios match their causes: ilman-g ≈ 1/9,81; pascaleina 1000; ei-tiheyden-muunnosta 10⁻³ (hp-vesi) or 10³ (hp-syvyys, where p is converted and ρ is not); ei-paineen-muunnosta 10⁻³; syvyys-ilman-g ≈ 9,8; jaettu-h far off. The feedback describes exactly what produces each value.
- Densities are realistic: petrol 720–750, oil 800–900, cooking oil 910–930 kg/m³, water 1,00, sea water 1,02–1,03 g/cm³. g = 9,81. "Hydrostaattinen paine" and "veden aiheuttama paine" consistently mean the pressure caused by the liquid only (no air pressure), so $h=p/(\rho g)$ is correct.
- Step 7 checks (10 kPa/m) hold within rounding for every context.
- 7 steps, all three languages, every error has a text. `physics_phrases.py`: 0 hits.
