VERDICT: PASS
CONTENT-HASH: 26b1711cf5753b06

Quality audit (science, full), Esimerkkikoe FY1, 2026-11-30. Counts: Critical 0, Major 0, Minor 5.

## Blocking
(none)

## Polish
- **Minor (assessment, guardrail 7)** fy1-k5 b): the criterion "Toteaa, että alumiini on selvästi poissuljettu, koska sen tiheys on noin kolmasosa" takes 1 of 3 points for something the part does not ask ("Mistä metallista … todennäköisimmin? Perustele."). A student who argues "terästä, koska lähimpänä; muut kauempana" loses a point. Fix: "Sulkee perustellusti pois ainakin yhden muun taulukon metallin (esimerkiksi alumiinin, jonka tiheys on noin kolmasosa)."
- **Minor (accepted methods)** fy1-k5 d): the three criteria each require one specific improvement, and there is no `### Hyväksytään myös`. Other valid improvements earn nothing, for example a larger number of screws read on a finer scale, an overflow can, or repeating the reading from eye level at the meniscus. Fix: add "Hyväksytään myös: muu perusteltu keino, joka pienentää tilavuuden suhteellista epävarmuutta tai poistaa systemaattisen virheen."
- **Minor (B, guardrails "Showing uncertainty")** solutions.md fy1-k5 c): "Tiheys on välillä $7{,}1$–$8{,}3\,\text{g/cm}^3$". This is a worst-case estimate; the true value lies inside only probably. Fix: "Tiheys on todennäköisesti välillä …". The rubric's "Tiheys on välillä" needs the same change.
- **Minor (B, unstated condition)** solutions.md fy1-k7 d): "Pakkauksen neliömassa $80\,\text{g/m}^2$ on tarkka arvo". It is a nominal value; manufacturers' tolerances are a few per cent, comparable to the 2 % of the thickness. Fix: "Oletetaan neliömassa tarkaksi; todellisuudessa sillä on valmistajan toleranssi, joten tiheys ilmoitetaan kymmenien tarkkuudella."
- **Minor (no basis in course)** solutions.md fy1-k4 b) Järkevyys: "Noin puolentoista sekunnin heilahdus sopii noin puolen metrin mittaiselle heilurille". The claim is right ($L = g(T/2\pi)^2 = 0{,}50\,\text{m}$), but the pendulum law is not in FY1, so a student cannot check it. Fix: base the check on the data instead (for example, every accepted result is within ±0,3 s of the mean) or name the source.

## Checked
- One script recomputed every number, agreeing with answers.py:
  - k1 f 16,8 → 17 km/h; k1 j densities 0,80 / 2,7 / 2,0 / 7,9, order A, C, B, D.
  - k2 fit −0,1174 cm/min and 15,02 cm, the line through (51 min; 9,03 cm), t(2,0 cm) = 110 min.
  - k3 642,9 s and 2057 m; extremes 1800 m and 2354 m. The 6 % + 7 % ≈ 13–14 % decomposition is correct.
  - k4 14,22 s, ±0,3 s, T = (1,42 ± 0,03) s; 16,8 s ≈ 11,8 swings.
  - k5 7,68 and 7,11–8,35 g/cm³.
  - k6 through-origin fit 9,71 m/s², two-point 9,68 m/s², 42 km/h (also 42 with 9,81 m/s²). The filter data are exactly $1{,}5\tanh(gt/1{,}5)$, a correct quadratic-drag shape.
  - k7 through-origin fit 0,1020 mm/sheet, residuals ≤ 0,6 mm, ρ = 784 kg/m³.
- Osa 1: each item has exactly one correct option. Unit analysis of all four d) options is right; the walk figure's data (0→6 m, rest, 6→2 m) make h)'s key correct and its distractors wrong.
- Guardrails are followed:
  - outlier kept until the cause is checked (k4 a);
  - half-range called a cautious estimate (k4 b);
  - overlap means "sopivat yhteen", not "equal" (k1 g);
  - origin line justified physically (k7 b);
  - extrapolation limits stated (k2 d, k6 d);
  - systematic vs random error distinguished correctly (k4 d).
- Points: Osa 1 10 × 2; every Osa 2 task 15; Osa 3 tasks 20. Criteria sums equal the part points, with the maximum 20 + 30 + 20 = 70.
- Scope: s = s0 + vt, v = gt, ρ = m/V, units and measurement only. Air resistance appears qualitatively; no forces or energy are needed.
- All invented data are marked `source: example`.

## Scores
- Dimension 1 (physics and maths correctness): **4**. Every key, number and model is right and the data are physically coherent; a few unstated conditions and a rubric criterion beyond the question.
- Dimension 6 (experimental reasoning, science side): **5**. Outliers, systematic vs random error, reading uncertainty of a difference, stacking to reduce relative uncertainty, model validity and extrapolation are all assessed with correct model answers.
