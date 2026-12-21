VERDICT: PASS
CONTENT-HASH: 928cd137429d842f

## Blocking

## Polish
- lesson.md:140 — "points to the side of the centre of the circle" is weaker than needed and reads oddly in English; in uniform circular motion the net force points towards the centre — write "points towards the centre of the circle" (the magnitude stays for the next chapter).
- lesson.md:161 — the formula name says "rotational frequency", the text and glossary say "rotation frequency" — use one term (as the MAFY name allows).
- inquiry.json koe-1 — the varied parameter is r, but the question tested is the cutting point (not a sim parameter); the intro says this, but a "cut position" column (or a note that α is the same at every point) would make the table match the claim "wherever the string broke".

## Checked
- One script recomputed every number of lesson.md, inquiry.json (kertaus 9.42/4.71/3.0; predictions 1.57/3.14 m/s, ratio 2.0; siirto 29.9 km/s and mistakes 4.76, 107589, 29886; check 2 72.0 m/s and mistakes 144, 4320; Etsi virhe 13.2 → 6.6, 26.4) and exit-ticket (0.25 1/s, 4.0 s, ×3.0); all agree with lesson-answers.py and the texts.
- Worked example: symbolic v = πd f before substitution, conversions right, 28.9 → 29 m/s with two figures from 46 cm, independent check via T = 0.050 s and km/h.
- Definitions: velocity vs speed, tangent direction, acceleration as change of velocity, f = 1/T, v = 2πr/T consistent across theory, summary, glossary, options, feedback, model answers, exit ticket.
- Scope: no ω, no rad/s, no a_n magnitude (deferred by chapter name), as the scope note requires.
- Causality: string-break by Newton's first law with friction small and vertical forces cancelling stated; hammer throw "seen from above", horizontal forces only, air resistance small.
- Prediction 1: exactly one correct option; each distractor's feedback correct; option figures (tangent, radial, curve, diagonal) show the meant paths.
- sim.js: position exact on the circle, v tangent and constant, release continues with the release velocity, boards time from r² + v²τ² = R², α and v_cut from actual displacement (90.0°, same speed), Δv over T/12 = 2v·sin 15° (1.63 m/s at r = 2, T = 4, matches readout), zero after release; Δv panel's own scale is stated in the model box.
- Experiments: initial values in slider ranges and steps; locked parameter isolates the varied one; simState gives alpha, v, vIrti, s, t, f.
- Figures: two-radii (to scale) has s_B = 2 s_A, v_B = 2 v_A on the same radius; tangent and Δv figures geometrically right.
- Significant figures of all checks justified by the limiting datum; tolerances accept correct rounding.
