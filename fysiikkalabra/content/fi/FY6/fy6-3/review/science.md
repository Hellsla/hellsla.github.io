VERDICT: PASS
CONTENT-HASH: 1f57fd80772eabf8

## Blocking

## Polish
- inquiry.json:502 (simulaatio howto) — "lanka on piirretty mittakaavassa" holds for the length (80 units per metre) but not for the thickness: sim.js draws `th = 3 + 12·A`, so a fourfold A gives about 1.9 times the thickness, not the twofold diameter. A student could read that as being to scale too — write "langan pituus on piirretty mittakaavassa" (as sim-spec.md already says).
- inquiry.json:503 (sim model) — the wire stays at constant temperature even at 4,8 A (l = 0,50 m, A = 0,40 mm², U = 3,0 V), where a real thin wire would warm noticeably. The model box already says the temperature stays the same; you could add "mallissa" to keep it from reading as a fact about real wires.

## Checked
- Recomputed in one script: Q = It = 40 C and the distractors 2,5 / 0,40 / 14; lamp model I(1,5 V) = 0,182 A, I(3,0 V) = 0,250 A, ratio 1,38, U:I 8,26 → 12,0 Ω; tangent dU/dI at 3,0 V = 26,7 Ω (the student's 27 Ω); wire 2,50/5,00 Ω, 0,600/0,300 A; koe 4 5,00/2,50/1,25 Ω; worked example l = RA/ρ = 4,8 m (2,5 Ω per metre); siirto 0,408 Ω, mistakes 0,204 and 4,08·10⁻⁴; exit ticket 150 Ω, ¼; nichrome/copper 64,7. All agree with lesson-answers.py and the text.
- tarkistus-2: a least-squares line through the origin over the five points in figures.py gives 22,0 Ω; the solution reads the slope from the fitted line and the origin (guardrail followed), and the origin is justified physically.
- Ohm's law stated with its condition (metal, constant temperature) everywhere: theory, glossary, summary, misconception section, tarkistus-1, model answers. R = U : I as a definition is kept apart from Ohm's law; the error-spotting item rightly says R = U : I applies to the lamp too.
- Mechanism: ion vibration, collisions, energy into internal energy (wording follows the guardrail), R(T) rising for metals, constantan an exception.
- Figures: the curves figure is to scale (resistor 10 Ω, lamp point 0,25 A at 3,0 V, dashed chord 12 Ω); the measuring circuit has the ammeter in series, the voltmeter in parallel and current arrows from + to −; the wire figure shows R, 2R, R/2; the option graphs fit their options (1,55× / 2,83× / constant).
- Sim: the code implements the stated models (10 Ω; the lamp power law, said to be a fitted model; ρl/A with mm² → m²); the dots move from + to − along the loop and through the wire; graph ranges cover every reachable current (max 4,8 A for the wire, 0,30 A otherwise); the meters are ideal, as stated.
- Experiments: koe-1/2 lock the component and vary U; koe-3 locks U and A and varies L; koe-4 locks U and L and varies A; the slider steps reach every value asked for; simState gives I.
- Exactly one correct option in each choice item; each distractor's feedback names the actual error.
- The resistivity table matches standard values; scope is inside FY6 (Ohm, characteristic curve, resistivity).
