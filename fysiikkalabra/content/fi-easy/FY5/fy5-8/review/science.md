VERDICT: PASS
CONTENT-HASH: ebb6f29dc41c825b

## Blocking

## Polish
- lesson.md (Jousen voima ja jousta venyttävä voima, "Voimamittari näyttää ...") — the cart-and-hand setup has no force meter in it. Say where it would sit (between the hand and the cart).
- lesson.md (Kaava, k sentence) — "kun jousta venytetään yhden metrin": "venymän metriä kohti" (as the glossary has it) avoids suggesting a real 1 m stretch.

## Checked
- Round-1 Blocking fixed: inquiry.json mittaus, Järkevyys now reads "suhteellinen mittausepävarmuus on suurin". With the same absolute uncertainty (1 mm), the relative uncertainty of x goes from 5,9 % at 1,7 cm to 1,0 % at 9,8 cm, so the claim holds. The pointwise k values (28,9–30,7 N/m) show that the line is more reliable than one point.
- Diff since round 1 (git): only that sentence and one line of sim.js. `p.stroke(...INKC)` is restored before the hand's finger lines. That line only draws the picture: it changes no physics, simState key, arrow or scale.
- One script recomputed the lesson numbers with my own formulas and printed them next to lesson-answers.py: springs B ±5,0 N, E_p 0,0625/0,250 J, slope 40 N/m, the fish's 392,4 N/m and 0,1766 J, the fit 29,95 N/m, the read 30 N/m, the pinball's 3,354 m/s, check-2's +10 N, check-3's 0,15 m and the exit's 1,0 J. All agree.
- F = −kx (sign, origin at rest length, elastic limit, horizontal spring) and E_p = ½kx² as the triangle area: unchanged from round 1 and still correct.
- The Newton III pair (F vs F_v) is consistent across the theory, figures, worked example, sim calc box and exit ticket.
- Choice items: exactly one correct option each. The distractors' feedback is right and its model values match the sim (k_B = 50 N/m).
- Experiments: the setups isolate x (exp-1/2) and the spring (exp-3). simState gives F, Fk, Fv and Ep.
