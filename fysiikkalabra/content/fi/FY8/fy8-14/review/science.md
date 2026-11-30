VERDICT: PASS
CONTENT-HASH: 2e28ff7a0d878d83

## Blocking

## Polish
- lessons/FY8/fy8-14/lesson-answers.py:898 — comment still "772,0 MBq -> 770 MBq" — write "-> 772 MBq".
- lesson.md:124 — the "tai … vai … tai" chain is hard to parse — split: röntgenfotoni jarrutuksessa tai sisäkuoren siirtymässä, gammafotoni ytimen siirtymässä tai annihilaatiossa.
- lesson.md:335 — "150 000-kertainen näkyvän valon fotoniin" holds only for violet (3,3 eV); for all visible light 150 000–310 000 — add "violetin" or say "satojatuhansia kertoja".
- sim-spec.md — seed 73 is called typical, but at N = 10 it gives 18 cm against a median of 4,2 cm over 100 seeds; the feedback already says small N varies, so this is only a wording point.

## Checked
- Round-1 fixes: siirto 300·2^(150/110) = 772,0 MBq, three significant figures, clock times exact; mistakes 116,6/600/304,8; gamma naming includes annihilation.
- Worked example: n_A = 2,353, n_B = 4,198, 2^1,845 = 3,59 → 3,6; symbolic first; real two-route check.
- Interpret table from XCOM μ/ρ: d½ 1,85/0,271, 3,37/1,15, 4,06/1,95 cm; 20 cm tissue 0,055/1,6/3,3 %; ratios ≈7 and ≈2; one correct option.
- m_e c² = 8,187·10⁻¹⁴ J = 511 keV; f = 1,2355·10²⁰ Hz; mistakes 1,24·10¹⁷, 7,71·10³⁸.
- Time of flight: 0,40 ns → 6,0 cm toward the first detector; 0,3 ns → 4,5 cm.
- TT 80×, Tc-99m 6,3 %/24 h, 25 kGy ≈ 6 K, Am-241 1,6 %/10 a, C-14 0,23 %, Pb 3,9/0,26 mm → 15×, FDG 5,7 mSv, 5·0,40 = 2,0 Gy.
- Kontrasti graph to scale (half points 3,4, 1,1, 2,2 cm; ends 0,196 and 0,0065).
- Sim generator, back-projection and readouts = lesson-answers.py (18,4/4,0/1,4/0 cm; 10/5/26/25,5 %); my 100-seed run supports "20 … noin 100"; simState gives virhe, osuus at koe-1's locked values; model limits stated; tumour concentration 44–56× ("monikymmenkertainen").
- Predictions 1–3, kertaus, virhe, tarkistus-1: exactly one correct option, distractor feedback right.
- tarkistus-3 model answer and exit ticket agree with the theory.
