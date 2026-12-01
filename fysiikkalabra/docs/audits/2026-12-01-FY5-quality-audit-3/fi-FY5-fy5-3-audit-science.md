VERDICT: PASS
CONTENT-HASH: eb9ef072c678baf2

## Blocking

## Polish
- lesson.md:5–7 (hero, pics/fy5/fy5-3-hero.webp) — Minor, C. I measured the arrows in perspective. They are roughly tangent: the front child's arrow points left and slightly down along the platform ellipse, and the arrow lengths are about 252 px and 121 px, about 2 : 1. They are drawn at chest height, though, and both seem to aim at the central pole. A student can read this as velocity pointing towards the centre, which is the misconception the chapter fights. Fix: draw the arrows at floor level along the rim direction, or give the visual reviewer or the teacher a second look.
- lesson.md "Kaava: Ratanopeus" — Minor. The `kaavat` label is MAFY's *kierrostaajuus*, but the text and the glossary call $f$ *pyörimistaajuus*. Both names are right. Add "eli kierrostaajuus" once at its definition so the two names do not look like two quantities.

## Checked
- One Python run recomputed every number with my own formulas: the worked example (π·0,46 m·20 1/s = 28,90 m/s → 29 m/s, 0,050 s, about 104 km/h), the kertaus (9,42 / 4,71 / 3,0 m), the predictions' model values (1,571 / 3,142 m/s, ratio 2,0), Etsi virhe (13,19 / 6,60 / 26,4 m/s), siirto (29,886 km/s; the mistakes 4,757, 107 589 and 29 886), tarkistus-2 (71,99 m/s; 144,0 and 4320) and the exit ticket (0,25 1/s, 4,0 s, 3,0). All agree with lesson-answers.py and the text. The significant-figure reasons hold.
- Definitions: velocity as a vector, speed versus velocity, acceleration as a change of velocity, and that the net force points inwards. All are consistent with FY4, with no ω and no rotational dynamics (scope note).
- Model conditions are stated where they are used: low ice friction, vertical forces cancelling, air resistance small (hammer), and the Earth's orbit modelled as nearly circular.
- The tangent figure is right: at the top, moving counterclockwise, the velocity points left. The release figure has equal steps on the arc and on the line (about 98 px), and the release at the bottom goes right. The Δv figure has equal |v₁| and |v₂| (297 and 298 px) and Δv pointing inwards, with v₁ and v₂ labelled in the order of the counterclockwise motion.
- The two-radii figure is to scale as it claims: radii 351 and 701 px, arrows 129 and 261 px, arrows perpendicular to the radius (cos ≈ 0,02).
- Prediction 1 option figures: the puck is lower right on a counterclockwise path. Tangent (up and right), radial, continuing on the circle and horizontal (45° between the two) are each drawn as their option says. Exactly one option is correct, and each piece of feedback is right.
- sim.js: the position comes from the exact circle. After the release the motion is a straight line at the release velocity. α is measured from the actual displacement (90,0°), v_irti = v, and the boards' time is √(R²−r²)/v. Δv̄ is computed over T/12 and is 0 after the release. Its limits are stated in `model`.
- The experiments: koe-1 and koe-2 lock T and vary r, and koe-3 locks r and varies T. simState gives alpha, v, vIrti, s, t and f at those values.
- The johtopaatos and tarkistus-3 model answers and criteria match the theory. Hook, theory, summary and exit ticket are consistent.

## Scores
- 1 Physics and mathematical correctness: 5. Every number reproduces, the models' conditions are stated, the figures are correct and the one that claims to be to scale is.
- 6 Experimental reasoning (physics of the models): 4. The sim's values are labelled model values, the controlled variables are right and the measured keys exist. The release angle follows from the model by construction, and the text says so honestly.
- Findings: 2 Minor (both C or wording), 0 Major, 0 Critical.
