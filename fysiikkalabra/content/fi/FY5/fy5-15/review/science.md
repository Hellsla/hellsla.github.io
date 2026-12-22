VERDICT: PASS
CONTENT-HASH: dc411e668a2be70e

## Blocking

## Polish
- lesson.md:415 — "tyypillisesti vain noin 1 %" is low for PA horn speakers (often a few per cent) — "yleensä vain muutaman prosentin tai alle".
- inquiry.json siirto — "Juhlasali" with "ei heijastu" clashes with lesson.md:125 (reflections indoors). The assumption is stated (C), but an outdoor setting would fit better.
- sim.js:948,952–953 — 'Kaiuttimia', 'Nopeus' and the speed options are written in the code, not in the lang strings (not physics).

## Checked
- One script recomputed everything with my own formulas, and it matches lesson-answers.py: koe 1 (96,0 / 90,0 / 84,0 / 77,9 dB; 3,98 / 0,995 / 0,249 / 0,0622 mW/m²), koe 2 (90,0 / 93,0 / 96,0 / 100,0 dB), the example (3,98·10⁻³ W/m², 5,0 W), 83,0 and 70,4 dB, siirto 0,969 dB (mistakes 3,01 and 1,76), virhe 3,16·10⁻⁶ W/m² (the wrong one 8,1 dB), tarkistus-2 = 100, exit ticket 1,0·10⁻⁴ W/m² and 84,8 dB.
- Example: solved symbolically first, 2 significant figures justified by the whole-dB level (1 dB ≈ ×1,26), and the 90–100 dB range is a real check.
- Figures: kuvaaja is to scale (P = 4π mW; 90,0 / 84,0 / 78,0 / 71,9 dB; px scales checked); the summa bars are to scale; the kartio areas A/4A/9A and the asteikko decades are correct.
- Conditions are stated: point source, no reflection or absorption, independent sources, coherent sources excluded. Sound pressure level vs intensity level and A-weighting are correctly limited to free fields.
- sim.js implements I = NP/(4πr²) and L = 10 lg(I/I₀). simState gives ImW and L. The locks isolate r in koe 1 and N in koe 2, and r = 1/2/4/8 m can be reached. The values are called model values, and the arcs' pace is said not to be the speed of sound. The screenshots match.
- Predictions, tarkistus-1, virhe and kertaus: exactly one correct option in each, and each distractor's feedback is right.
- Perceived loudness is consistent: 10 dB ≈ twice as loud, 20 dB ≈ four times, 6 dB ≈ a third quieter.
- Scope: FY5 intensity level only. Hash at start and end: dc411e668a2be70e.
