VERDICT: PASS
CONTENT-HASH: 4afca2982fcedde8

## Blocking

## Polish
- assets/sims/fy8/fy8-13/sim.js:1032–1050 — photon picture is a flat fan, so window flashes fall about as 1/r, not 1/r²; disclosed in Mallin oletukset (C) — optionally decide each photon's hit at emission with probability ∝ (1 m/r)² · trans.
- inquiry.json siirto Vastaus — sig-fig reason lists only the 3-figure data — optionally add that 15 min is a set time span, so exact.
- inquiry.json tarkistus-2 Järkevyys — "energia on siis hieman suurempi" assumes equal concrete density — optionally "luultavasti".

## Checked
- One script recomputed all numbers: sim values (r and lead series), 1 Gy → 2,4·10⁻⁴ K, radon 5 s fraction ≈ 10⁻⁵, 86 % natural, 68 % radon, Σw_T = 1,00, worked example 4,0 mSv, Etsi virhe 1,2 mSv, siirto 12,5 µSv and mistakes 37,5/25/50/750, check-2 25 cm → 2,5; all match lesson-answers.py and text.
- Round-1 fix: siirto data now three significant figures; 12,5 µSv justified; symbolic formula before substitution.
- sim.js: Hdot = 40/r² · (½)^(x/6,0) is the lesson's model; limits stated; simState gives r, x, t, Hdot; koe-1 and koe-2 lock the other parameters and isolate the varied one.
- Narrow-beam Cs-137 half-value layers from μ/ρ: lead 5,5 mm, concrete 3,9 cm — match text.
- STUK-A263 shares, 0,05–0,30 µSv/h, 300/200 Bq/m³, 20/1 mSv limits, ICRP 103 weights, radon chain and Po-218/Po-214 correct.
- Figures match their data (bar chart to scale; lead and concrete curves halve at 6 mm and 5 cm).
- Every choice item has exactly one correct option; distractor feedback correct.
- Effective dose, inverse-square law and half-value layer stated with their conditions.
- Worked example, explain model answers, exit ticket consistent with theory and summary; scope within FY8.
