VERDICT: PASS
CONTENT-HASH: fd5a4e0bf28ddcca
SCOPE: delta numbers,teacher-figure from cfb9d3fa52c4a16b base 9a71a93

## Blocking

## Polish
- assets/sims/fy8/fy8-13/sim.js:1043–1062 — the photon picture is a flat fan with a fixed window height, so the window flashes thin out about as 1/r, not 1/r². The model box says the readings are computed (C) — optional: decide at emission whether each photon hits, with probability ∝ (1 m/r)² · trans.
- inquiry.json simulaatio calc — "fotonit lähtevät tasaisesti kaikkiin suuntiin" while the picture shows a pot open towards the meter. The cone still diverges from a point, so this is harmless.
- lesson.md Taustasäteily — "kaukolennolla noin 3 µSv/h" is at the low end (cruise altitude is typically 3–6 µSv/h) — optional: "noin 3–5 µSv/h", with a source.
- inquiry.json tarkistus-2 Järkevyys — "energia on siis hieman suurempi" assumes the concrete has the same density — optional: "luultavasti".

## Checked
- **Delta (B 536) from cfb9d3fa52c4a16b; earlier checks stand.** Only the source of the dose limits in lesson.md changed. The decree 1034/2018 (read on Finlex) sets $20\,\text{mSv}$ a year for a radiation worker in 13 § and $1\,\text{mSv}$ a year for the public in 14 §, both as effective dose, so the citation is right. No number changed. Hash fd5a4e0bf28ddcca at start and end.
- One script recomputed every number: the sim series (40,0/10,0/2,50 µSv/h; 40,0/20,0/10,0/5,00/1,25 µSv/h), pysähdy 0,5 µSv/h, radon 5 s fraction 1,05·10⁻⁵, 1 Gy → 2,4·10⁻⁴ K, 86 % natural, 68 % radon, ×5 vs medical, Σw_T = 1,00, worked example 1,7 mGy → 33 mSv → 4,0 mSv, Etsi virhe 1,2 mSv, siirto 12,5 µSv and the mistakes 37,5/25/50/750, check-2 25 cm → 2,5 µSv/h. All agree with lesson-answers.py and the text.
- sim.js: Hdot = H1·(1/4πr²)·4π·trans = 40/r²·(½)^(x/6,0) is the lesson's model, and simState carries r, x, t, Hdot and H. koe-1 locks x and t, and koe-2 locks r and t, so each experiment isolates its varied parameter. The model box states the limits (no air attenuation, no scattered photons, no background).
- Narrow-beam Cs-137 half-value layers from μ/ρ: lead 5,5 mm and concrete 3,8 cm, which match the text (5,5 mm, about 4 cm).
- Bar chart to scale (63,5 px/mSv: 4,0, 1,10, 0,80). The lead curve passes 40/20/10/5 at 0/6/12/18 mm. The concrete curve (screenshot) halves at 5 cm.
- STUK-A263 shares, 0,05–0,30 µSv/h, 94 Bq/m³, 300/200 Bq/m³ (1044/2018), 20/1 mSv limits (1034/2018), ICRP 103 w_R and w_T, radon chain with Po-218/Po-214 alpha, stack effect in winter: all correct.
- Every choice item has exactly one correct option, and the distractor feedback is right.
- Inverse-square law, H = Ḣt and the half-value layer are each stated with their conditions.
- Worked example symbolic first, sig figs justified. Explain model answers, criteria and exit ticket agree with the theory and summary. Scope within FY8 central contents.
