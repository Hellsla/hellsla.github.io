VERDICT: PASS
CONTENT-HASH: e593275471730a17

## Blocking

## Polish
- lesson.md (Yleinen virhekäsitys), inquiry.json ennuste-1 and johtopaatos — "osuus pysyisi samana kuin yhden raon kanssa" assumes the two single-slit patterns almost overlap (the slits are close together compared with the envelope width). The sim and the patterns figure use that model, so this is acceptable at this level (C). — Adding "kun raot ovat lähekkäin" would make it exact.
- inquiry.json compton-data — "Comptonin mittaukset noudattivat niitä" slightly overstates the match, because Compton also saw an unshifted line from bound electrons at every angle. — Consider "siirtynyt viiva noudatti niitä".

## Checked
- Round-1 blocker fixed: the electron-microscope figcaption no longer gives wave nature as the reason for the finer resolution. It now says neutrally that the microscope images with an electron beam.
- The simulation change (commit fc39d2e) is graphics only: gradients, metal housings, glow and bulb lamps, histogram fill. The model is untouched: inten(), weights(), draw1(), the RNG, the counting interval and simState.
- In one script I recomputed the worked example: hf = 3,138·10⁻¹⁹ J, 3,19·10⁵ 1/s, d = 940,8 m, 0,0013 photons in the apparatus, a 1 mW laser gives 3,2·10¹⁵ 1/s, so the light is dimmed about 10¹⁰ times.
- Kaava: p = 1,33·10⁻²⁷ and 9,32·10⁻²⁴ kg·m/s (ratio 7032). The Compton table follows from λ_C = 2,426 pm: 0,0711/0,0718/0,0735/0,0752/0,0760 nm.
- tarkistus-2: 794,9 eV (θ ≈ 89°, a consistent setup). The mistakes 1,273·10⁻¹⁶ J and 5,17·10⁵ eV are right, and 2 significant figures follow from Δλ.
- siirto: F = 2IA/c = 290,5 µN. The mistakes 145,3, 9,08 and 2,905·10⁻⁴ are right, and 29,6 mg is the mass whose weight matches the force.
- virhe: 1,27·10⁻³⁶ vs 1,27·10⁻²⁷ kg·m/s. pysahdy: 200, 2000, √N ≈ 14 and 44. Exit ticket: 700/450 ≈ 1,6.
- I replayed the sim with my own Park–Miller code. One slit at x0 = 1 mm gives 43/1000 (expected 4,27 %), two slits give 3/1000 (0,27 %). These match ennuste-1, ennuste-2 and johtopaatos.
- koe-1 and koe-2: the initial and locked values isolate raot or reitti, simState gives N, n and osuus, and the slider reaches 1 mm. The model box states every simplification. A sim screenshot at 1280 px was checked.
- Every choice item has exactly one correct option, and the distractor feedback is right. The figures (patterns, option figures, Compton momentum triangle) agree with the model. Scope is inside FY8 (no de Broglie wavelength).
