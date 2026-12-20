VERDICT: FAIL
CONTENT-HASH: ef747c2263dfb89b

## Blocking
- inquiry.json `ennuste-2` feedbacks, `johtopaatos` model; sim.js `p.draw` brightest-pixel loop (`img[k] > m`) — **B**: "brightest spot" is undefined when pixels tie, and at the N values cited they do. Rebuilt model (matches live `simState`): 5 equal maxima at N = 10, 8 at N = 20, 3 at N = 50. The first in scan order (topmost) is reported: "18 cm at N = 10" is (14, 19) cm, outside the body. At N = 50 the tumour pixel (5, 3) is itself among the brightest (9 hits), yet the text says "only 1.4 cm" away. The evidence depends on pixel order, not physics. Fix: resolve ties physically (e.g. smooth before the maximum, or the tie nearest the brightness centroid) and update cited values in ennuste-2, johtopaatos, sim-spec; at minimum state the tie rule in `calc` and rephrase the N = 50 claim.

## Polish
- lesson.md Kaava: "about 150 000 times a visible photon" (3.3 eV) vs `tarkistus-2` 2.6·10^5 (2 eV); use one reference or "150 000–300 000".
- inquiry.json `simulaatio.calc`: "Lines through the tumour" counts only the first tumour in the two-tumour case; say so.
- inquiry.json `tarkistus-3` model and criterion 2: inverse-square holds at distances large compared with the patient; add "at a distance".

## Checked
- All lesson numbers recomputed: example 3.59 → 3.6; 511 keV; 1.24·10^20 Hz and mistakes; 772 MBq and mistakes 116.6/600/304.8; Tc 6.3 %/day; Am 1.6 %/10 a; 6.0 K; TOF 4.5 cm; 80×, 6.0 cm, 1/8.
- Interpret table vs NIST XCOM (water, ICRU-44 bone): d½ and 20 cm transmissions right; lead d½ 3.8–3.9 mm / 0.25 mm.
- Kontrasti graph is to scale (markers and end values).
- Sim JS generator = lesson-answers.py; Playwright values at N = 10/20/50/200 equal Python's; koe-1 isolates N; `virhe`, `osuus` in `simState`; model limits stated.
- Exactly one correct option in every choice; distractor feedback right.
- Theory (X-ray production, contrast, FDG non-specificity, coincidence/TOF, fractionation, Radiation Act principles, sterilisation) correct and in FY8 scope; exit ticket and summary consistent.
