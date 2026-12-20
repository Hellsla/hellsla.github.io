VERDICT: PASS
CONTENT-HASH: 55b6648de449f396

## Blocking

## Polish
- lesson.md:256: "noin 150 000-kertainen näkyvän valon fotoniin" holds only for violet light (3,3 eV). Tarkistus 2 uses 2 eV, which gives 2,6·10^5. Fix: write "violetin valon fotoniin", or give a range of 150 000–300 000.
- lesson.md:17: "Volframilla piikit ovat noin 59 keV:n kohdalla". The Kα lines are at 58–59 keV and Kβ is at about 67 keV, and K lines need U > 69,5 kV. Fix: write "voimakkaimmat piikit". This is a level C simplification, so it is optional.
- inquiry.json:88 (ennuste-2 correct feedback): the text says "jo 20 … tai vasta noin 100". I ran the same model with seeds 1–100: the brightest pixel is within 1 cm of the tumour already at N = 10 in 22 % of runs, and only after N > 100 in 4 %. The wording is not wrong because it says "voisi". Optionally write "jo 10 … tai vasta yli 100".
- lessons/FY8/fy8-14/lesson-answers.py:923: the comment says 116,5, but the value is 116,58, and the inquiry's mistake value is 116,6. Only the comment is wrong.

## Checked
- I recomputed every number in my own script. Worked example: n_A 2,353, n_B 4,198, ratio 3,59 → 3,6. Siirto 772 MBq, with mistakes 116,6, 600 and 304,8. Tarkistus 2: 1,235·10^20 Hz, with mistakes 1,24·10^17 and 7,71·10^38. Also E_γ 511,06 keV, Etsi virhe 0,054, Tc-99m 6,3 % left after 24 h, Am-241 1,6 % lost in 10 a, sterilisation ΔT 6,0 K, TOF 4,5 cm, the pysähdy 6,0 cm and 80×.
- Interpret table: half-value thicknesses from NIST μ/ρ (1,85/0,27, 3,37/1,15, 4,06/1,95 cm), 20 cm transmission 0,05 %, 1,6 % and 3,3 %, ratios about 7 and about 2. Exactly one correct option.
- Kontrasti graph, which says it is to scale: the axis scale, the marked points (1,1 cm, 2,2 cm, 3,4 cm) and both curves at 8 cm match I = I0·(1/2)^(d/d½).
- Sädehoito figure, ennuste-3 and lesson-answers agree: 5 × 0,40 = 2,0 Gy.
- Sim code against lesson-answers.py: the seeded generator, back-projection, brightest pixel and share are the same. In Playwright, the preview at N = 10/20/50/200 gave virhe 18,4/4,0/1,4/0 cm and osuus 10/5/26/25,5 %, which match ennuste-2, the conclusion's model answer and the sim spec.
- koe-1: kohde and ilmaisu are locked, only N is varied, the slider step of 10 reaches every N asked for, and simState carries virhe and osuus.
- The model box's limits are stated (no time of flight, attenuation, scatter, randoms or positron range; 2D ring). Its tumour-to-body concentration ratio is about 44–56 in 2D, which matches "monikymmenkertainen".
- Physics claims: eU limit, Z dependence of photoabsorption, 511 keV from m_e c² and why the photons go back to back, scatter rejection by energy, fractionation, dose-limit principles (20 mSv per year for workers, no limit for patients), lead half-value thickness 3,9 mm vs 0,26 mm.
- Every distractor's feedback (kertaus, ennusteet 1–3, rontgen, virhe, tarkistus 1) says correctly why it is wrong. The exit ticket and the explain model answers agree with the theory.
- Scope matches the FY8 central content "ionisoivan säteilyn … soveltaminen lääketieteessä ja teknologiassa".
