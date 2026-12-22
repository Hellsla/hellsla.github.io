VERDICT: PASS
CONTENT-HASH: 4ab0e64ef89b7a15

## Blocking

## Polish
- inquiry.json `virhe` (cosine option feedback) — "The expression $Fd\cos\alpha$ would correspond to the component along the arm" is loose: $F\cos\alpha$ is the component along the arm, and that component has no moment — say "uses the component $F\cos\alpha$ along the arm, whose line of action passes through the axis".
- inquiry.json `siirto` solution — the answer has three significant figures and the reason names only $12.0\,\text{kg}$ and $3.00\,\text{m}$; the angle $40^\circ$ is given to two — either write the angle as $40.0^\circ$ or mention it in the rounding reason.
- inquiry.json `check-1` (oblique option) — "$30^\circ$ to the plane of the door" gives $r = d\sin 30^\circ$ only for a horizontal force; a level-appropriate simplification (C), and "horizontal" would make it exact.

## Checked
- One script recomputed every number in lesson.md, inquiry.json and exit-ticket.json with my own formulas (worked example 76.1 Nm and 84 Nm; kertaus 589 N and 6.1; virhe 10, 17.3, 20 Nm; siirto 135.3 Nm and the mistakes 176.6, 113.5, 270.5; check-2 1.9, 7.6, −1.9; exit 20 and 25 Nm). They all match lesson-answers.py and the text.
- The sim's thresholds on the slider grid (30 Nm and 60 Nm): exp-1's smallest loosening forces are 300, 200, 150, 120 and 100 N, all on the 10 N steps and inside the 300 N maximum. Exp-2's moments are 80, 69, 57, 40 and 40 Nm, so the nut loosens at 90° and 60° only. pred-1, pred-2, the exp-1 numeric answer (30) and the conclusion's model answer agree with this.
- Experiment setups: exp-1 locks the nut and α and varies d, measuring F; exp-2 locks the nut, F and d and varies α. Both isolate the varied parameter, and simState gives the measured keys F, r, M and tulos.
- sim.js: $r = d\sin\alpha$, $M = Fr$, a floating-point margin of $10^{-6}$ when testing $M \ge M_0$. The moment arrow is anticlockwise for every α in 0–180°. The foot of the lever arm and the right-angle mark are correct. The model box states its limits (no rotational dynamics, weight of the spanner ignored, M0 hidden).
- Definitions: line of action, lever arm (a perpendicular distance), Nm against J, sign convention and net moment. They agree with the glossary and the summary.
- Figures: in varsi and kulma, α is drawn to the extension of the handle, and the triangle's angle at the point of application equals α (vertical angles). The rod in suunta: an upward force at the right end turns it anticlockwise (+), a downward force clockwise (−). Door figure: F3 acts along the door.
- Scope: moment and rotation only, with no angular quantities or rotational dynamics (scope note). Equilibrium is deferred to the next chapter.
- Assessment: exactly one correct option in each choice item, and every distractor's feedback is physically right (locked door: the moment is not zero; a push near the hinge: small but non-zero).
