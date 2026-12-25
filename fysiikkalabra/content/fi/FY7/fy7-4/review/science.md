VERDICT: FAIL
CONTENT-HASH: d22ce06fc9e1663a

## Blocking
- lesson.md:106 and 114 — **B.** The two-wire section gives B₁ = μ₀I₁ : (2πr) and F = μ₀I₁I₂l : (2πr) for any "rinnakkaiset virtajohtimet", with l only "rinnakkain kulkevan osan pituus". Both hold only for long, straight wires (r much smaller than the length); the section never says so. The former ampere definition in the same paragraph needs it too: at 1 m apart, wires of ordinary length do not give 2·10⁻⁷ N per metre. — Open with "Kahden pitkän, suoran ja rinnakkaisen virtajohtimen välillä …", add after the symbols that the formula holds when r is much smaller than the wires' length, and write "1 m:n päässä toisistaan olevien hyvin pitkien suorien johtimien" in the ampere sentence.

## Polish
- lesson.md:187 — the summary repeats F = I₂lB₁ with B₁ = μ₀I₁ : (2πr) — add "pitkien suorien johtimien" to match the fix above.
- inquiry.json, `siirto` solution, Periaate — says the field is equally large along the whole run without the reason — add that 1,5 cm is much smaller than 2,0 m, so the long-wire formula fits.
- inquiry.json, `simulaatio` model — "Vain johtimen vaakasuora alaosa on kentässä", but the side view draws the leads' lower ends between the poles — say that forces on the leads are horizontal wherever they are in the field.
- inquiry.json, `hook` — a mains table fan usually has an AC motor whose field comes from coils, not a permanent magnet — "magneetti tai sähkömagneetti" would be exact.

## Checked
- All lesson and inquiry numbers recomputed with own formulas: agree with lesson-answers.py.
- Worked example: l = 4,90 m, F = 6,98 N ≈ 7,0 N, about 70 times the 10 g cone's weight.
- Sim readings at 0, ±3, ±6 A and 0°, 30°, 60°, 90° match every feedback and the conclusion (B = 0,080 T).
- Sim code: F = IlB sin α, force direction in both views, third-law sign of the reading.
- Experiments 1 and 2 isolate I and α; simState gives `lukema`.
- Figures: force directions in swing, hand rule, motor, speaker, angle and wires follow I × B.
- Commutator timing; radial against homogeneous field in the loudspeaker.
- Choice items: one correct option each, feedback right.
- Numeric mistakes (cm, missing 2π, 1 m, cosine, 90°) give the stated values.
- Exit ticket: 0,30 N; east × north = up.
