VERDICT: PASS
CONTENT-HASH: d9849dde2d8d266b

## Blocking

## Polish
- lesson.md:259 (figure `electron`) — the dashed path keeps curving upwards past the right end of the plates, where the field is small — end the curvature at the plate end, straight beyond it.
- lesson.md:194 — "under a thundercloud ... tens of kilovolts per metre": at ground level typical values are about 5–20 kV/m (corona limits it) — "more than ten kilovolts per metre" is safer.

## Checked
- One script recomputed every number with my own formulas, side by side with lesson-answers.py: kertaus 24 nN; 5.0·10⁴ N/C; 5.0·10⁵ V/m; electron 8.0·10⁻¹⁵ N vs 8.9·10⁻³⁰ N; oil drop q = mg:E = 4.81·10⁻¹⁹ C, n = 3.0006; virhe 4.0·10⁴, 400, 36; siirto a = qU:(md) = 1333 m/s², mistakes 1.33 and 2.67, weight 0.74 %, ≈136 g; exit 3.0·10⁵ V/m. All agree.
- Sim model solved independently (numpy, strip potentials by quadrature, direct field sum): koe-1 100 µN at all heights; koe-2 50/100/150 µN, E = 5.0·10⁴ N/C; koe-3 200/133/100/80/66.7 µN, Ed = 2000 V; koe-4 100, 100, 98.2, 92.4, 75.8, 52.6, 35.1 µN. Agrees with lesson-answers.py to ≥4 digits; field at centre points down.
- Profile figure ("to scale"): polyline pixels match the model (37.9 kV/m at plate end, 17.5 at 12 cm, 9.0 at 14 cm); converged (160 strips: 38.6, 9.2); "0–7 cm constant" holds (49.8 at 7 cm).
- Latest sim commit (20de34c) changes only drawing (gradients, shadows, arrowhead); Ex, Ey, F, direction logic and simState unchanged; simState gives U, d, q, x, h, F for every experiment.
- Experiments lock all but the varied parameter; initial values within slider ranges (koe-3 h = 1 cm ≤ d − 0.5 at d = 2 cm).
- Exactly one correct option in ennuste-1/2, tarkistus-1/2, kertaus, virhe; distractor feedback physically right; option figures match their texts.
- Sim model box states its limits (2D, ball does not change plate charge, sensor shows only electric force, model values).
- Conditions stated: small test charge; E = U:d only between large plates away from ends; constant acceleration "in vacuum when other forces are small"; siirto ignores weight and justifies it.
- Worked example: symbolic first, conversion shown, sign from force balance, real reasonableness check, 2 s.f.
- Figures test, plates, work, electron, abc: E and F directions right for each sign; C in abc lies outside the plate ends where lines are sparse. Scope within FY6 (Coulomb's law and uniform field).
