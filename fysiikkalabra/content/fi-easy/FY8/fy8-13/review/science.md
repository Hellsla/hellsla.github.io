VERDICT: PASS
CONTENT-HASH: 4afca2982fcedde8

## Blocking

## Polish
- assets/sims/fy8/fy8-13/sim.js:1032–1050 — the photon picture is a flat fan (±0,45 rad) and a hit is "photon crosses the window's 22 px band", so window flashes fall about as 1/r (roughly 26 → 11 → 5 per second at 1, 2 and 4 m), not as 1/r². The Mallin oletukset box says the photons only show the idea and the readouts are computed (C, not blocking). To make the picture agree with the law, decide each photon's hit when it is emitted, with probability ∝ (1 m / r)² × trans.
- inquiry.json siirto solution "Vastaus" — "kaikilla lähtöarvoilla … kolme merkitsevää numeroa" lists only the five 3-figure data. Optionally add that 15 min is a set time span, so it is exact and does not limit the answer (NOTES §2).
- inquiry.json tarkistus-2 Järkevyys — "Kuvaajan säteilyn energia on siis hieman suurempi kuin cesium-137:n" assumes concrete of the same density. Optionally write "luultavasti".

## Checked
- One script recomputed everything: sim model values 40,0/10,0/4,44/2,50 µSv/h (r) and 40,0/20,0/10,0/5,00/1,25 µSv/h (lead), 1 Gy → 2,4·10⁻⁴ K, radon fraction decaying in 5 s ≈ 1·10⁻⁵, 5,1/5,9 = 86 %, radon ≈ 68 %, Σw_T = 1,00, worked example 1,67 mGy → 33,3 mSv → 4,0 mSv, Etsi virhe 1,2 mSv, siirto 12,5 µSv with the mistakes 37,5, 25, 50 and 750, check 2 at 25 cm 2,5 µSv/h. All of them agree with lesson-answers.py and the text.
- The round-1 fix is in place: the siirto data now have three significant figures (1,00 m, 3,00 m, 12,0 mm, 6,00 mm, 1,80 mSv/h), so the answer 12,5 µSv with three figures is justified. The solution derives the formula symbolically before substituting.
- sim.js: Hdot = 40/r² · (½)^(x/6,0) matches the lesson's model, and the model box states the limits (point source, no air attenuation, no build-up, no background). simState gives r, x, t and Hdot. Koe 1 (x and t locked, r varied) and koe 2 (r and t locked, x varied) each isolate their parameter at the initial values.
- Narrow-beam half-value layers for Cs-137 at 662 keV, computed from μ/ρ: lead 5,5 mm and concrete 3,9 cm, which matches the text's 5,5 mm and about 4 cm. The model's 6,0 mm is stated as rounded.
- STUK-A263 figures, the outdoor range 0,05–0,30 µSv/h, the reference levels 300/200 Bq/m³ (1044/2018), the dose limits 20/1 mSv (859/2018), the ICRP 103 w_R and w_T values, and the radon chain with Po-218/Po-214 alpha emitters are all correct.
- The figures match their data: the bar chart is to scale (4,0 / 1,1 / 0,8); the lead curve passes 40 → 20 → 10 → 5; the concrete curve passes 80 → 40 at 5 cm and 20 at 10 cm.
- Every prediction, check and kertaus item has exactly one correct option, and every distractor's feedback gives the right physics and numbers.
- The effective dose is described with its conditions (an average person, small doses, not an individual's risk). The inverse-square law states when it holds (small source, little air attenuation). The half-value layer model states the scatter and build-up caveat.
- The worked example, the explain model answers and the exit ticket agree with the theory and the summary.
- Scope: everything is within the FY8 central content "ionisoivan säteilyn lajit ja biologiset vaikutukset".
