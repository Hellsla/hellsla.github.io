VERDICT: PASS
CONTENT-HASH: c73239ed5cba5398

## Blocking

## Polish
- lesson.md:65 — "niiden massa muuttuu kahdeksi fotoniksi": the pair turns into photons and its rest energy becomes their energy — "niiden massaa vastaava energia siirtyy kahdelle fotonille".
- lesson.md:19 (figure rontgen, aria-label) — "Luihin osuvat fotonit pysähtyvät": part of them passes, as the lesson's own numbers show — "Suuri osa luihin osuvista fotoneista pysähtyy".
- inquiry.json:134 (simulaatio.calc) — the line share is now counted for any tumour — "alle 1,0 cm:n päästä jonkin kasvaimen keskipisteestä".

## Checked
- Changes since the last PASS: Am-241 433 a leaves 98,4 % after 10 a ("noin 2 %" right); 511 keV against visible photons 1,7–3,3 eV gives 150 000–300 000; the sim's line share counts any tumour, and one-tumour values are unchanged.
- Recomputed with my own formulas: worked example 2,353; 4,198; 0,1957; 0,05449; 3,59. E = 511 keV; f = 1,235·10^20 Hz.
- siirto 772,0 MBq and its mistake values 116,6; 600; 304,8; Tc-99m 6,3 % after 24 h; 25 kGy in water 6,0 K; TT 80-fold; lead ratio 15.
- lesson-answers.py repeats the sim's generator: 4,1 / 1,0 / 1,0 / 0 cm and 30 / 20 / 30 / 32 % at N = 10, 20, 50, 200, as the feedback and model answers say.
- sim.js read: back-projection, seeded events and readouts match the model text; its limits (no scatter, attenuation, positron range or time difference) are stated. Judged from code, not run in a browser.
- Time-of-flight box: 2x = cΔt gives 6,0 cm towards the detector that fired first.
- Half-value thicknesses fit 60 keV (3,4 and 1,1 cm), and the energy is stated.
- Radiotherapy 5 · 0,40 Gy = 2,0 Gy; the simplification is stated.
- Every choice item has one correct option; feedback physics is right.
