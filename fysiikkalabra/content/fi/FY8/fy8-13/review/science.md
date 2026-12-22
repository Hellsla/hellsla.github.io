VERDICT: PASS
CONTENT-HASH: c4d812a0d2a8daea
SCOPE: delta numbers,teacher-figure from 748e72c7a792cd77 base 9a71a93

## Blocking

## Polish
- lesson.md:129 — "Kun säteilytetään vain osa kehosta" suggests the w_T sum applies only when part of the body is irradiated. It always applies. — Write "Efektiivinen annos saadaan, kun …" and keep partial irradiation as the example.
- lesson.md:28 — 5,1/5,9 = 86 %, which "noin 85 %" rounds a little low. — Optionally "yli 85 %".
- inquiry.json:364 (tarkistus-2, Järkevyys) — "hieman suurempienergistä kuin cesium-137:n" infers an energy from an invented curve. It is plausible: a 5 cm concrete half-value layer fits about 1 MeV. — Optionally "voi olla".
- sim.js beam() — in the 2-D photon fan the window flash rate falls about as 1/r, not 1/r². It is disclosed as a picture only, so C. — Optionally say so in the howto.

## Checked
- **Delta (B 536) from 748e72c7a792cd77; earlier checks stand.** Only the source of the dose limits in lesson.md changed. The decree 1034/2018 (read on Finlex) sets $20\,\text{mSv}$ a year for a radiation worker in 13 § and $1\,\text{mSv}$ a year for the public in 14 §, both as effective dose, so the citation is right. No number changed. Hash c4d812a0d2a8daea at start and end.
- All numbers recomputed in one script and equal to lesson-answers.py: koe 1/2 values, example 4,0 mSv, Etsi virhe 1,2 mSv, siirto 12,5 µSv and its mistakes, pysähdys, 1 Gy → 2,4·10⁻⁴ K, w_T sum 1.
- sim.js: Ḣ = 40·(1 m/r)²·(1/2)^(x/6), H = Ḣt/60. simState keys match. Each experiment locks the other two parameters, and the slider steps reach the requested values.
- Model limits (point source, no air attenuation, narrow beam, no background, 6,0 mm against a real 5,5 mm) and the neliölaki conditions are stated where they are used.
- Figures to scale: bar chart 4,0/1,10/0,80. Lead curve 40→20→10→5→1,25. Concrete curve 80→40 at 5 cm, ≈2,5 at 25 cm.
- ICRP 103 w_R/w_T, limits 20/1 mSv, reference levels 300/200 Bq/m³, average 94 Bq/m³, STUK-A263 breakdown, background 0,05–0,30 µSv/h.
- Cs-137 half-value layers from NIST μ/ρ: lead 5,5 mm, concrete 3,9 cm.
- Mechanisms: alpha from the solid progeny, the winter stack effect, ionisation density, inverse square.
- Exactly one correct option per choice item, and every distractor's feedback is right.
- Model answers, criteria and exit ticket match the theory. Sim numbers are called model values.
- Scope inside the FY8 central contents.
