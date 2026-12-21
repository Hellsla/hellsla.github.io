VERDICT: PASS
CONTENT-HASH: 54175025d00f903d

## Blocking

## Polish
- lesson.md "Systemaattisen virheen korjaus" — $x = x_\text{lukema} - \Delta x_\text{sys}$ assumes the error is the same at every reading (zero-point offset); the section's examples are all offsets, so this is fair (C). It would still help to add a few words such as "kun virhe on lukemasta riippumaton, kuten nollakohdan virhe", because "huonosti säädetty mittari" earlier in the text can also mean a scale (gain) error.
- lessons/FY1/fy1-3/lesson-answers.py:1010 — `inq-ice-corrected` (62,3 °C − 1,5 °C) matches no number in lesson.md or inquiry.json. Remove it, or use it in the text.
- inquiry.json exp-1 correct option and feedback — "noin $0{,}25\,\text{s}$". The model's half-range is 0,25 s at n = 5 and 0,26 s at n = 40. This is right as an approximation; "noin $0{,}25$–$0{,}26\,\text{s}$" would match the table exactly.

## Checked
- One script recomputed every number in lesson.md, inquiry.json and exit-ticket.json and agreed with lesson-answers.py. Values: worked example 19,09 s, 3,1817 s, 0,12 s, 3,8 %; check-2 2,08 % (mistake 4,2 %); transfer task 5,44 g, mistakes 5,6/27,2/4,8/28 g; exp-2 mean − T = 0,2995 s; exp-3 0,525/0,085 = 6,18; ice data 1,5 °C ± 0,1 °C (ratio 15); exit ticket 19,9 g and 2 %; pysähdy 4,4 s ± 0,2 s.
- Simulation readings from the fixed series G (mean ≈ 0, sd 0,96). The hook values 2,18/2,45/2,68/2,67/2,40 s are its first five readings. exp-1 at n = 1/5/40: difference −0,22/+0,076/−0,0005 s, half-range 0/0,25/0,26 s. These match every feedback and model answer.
- Karkea-virhe option feedback: the 4,31 s reading shifts the mean by 0,19 s and the half-range goes from 0,09 s to 0,62 s (×6,9). The 3,07 s reading is 0,05 s below the next one. Exactly one option is correct, and the outlier handling follows the guardrail wording.
- Figure error-types, to scale: the random set's mean is 2,406 s and the systematic set's 2,592 s (+0,19 s), as in the aria-label. Figure example-plot: dots, mean line and bar 3,06–3,30 s match the data. Figure range-half: the bar is the mean ± half the range.
- sim.js implements $t_i = T + \Delta t_\text{sys} + \Delta t_\text{sat} g_i$ rounded to 0,01 s, as the model box says. simState has the keys mean, puoli and vir. Each experiment locks the right parameters, and slider steps of 0,05 s reach 0,05/0,15/0,30 s.
- Terms follow the guardrails: mittausvirhe has a sign and mittausepävarmuus is positive and not a strict limit. Resoluutio is kept apart from uncertainty (hand timing ≈ 0,2 s), and half the range is a cautious estimate for the mean, not its uncertainty. The scale-reading sentence is in the guardrail's words.
- Each prediction and check option is correct or wrong as marked, with feedback that says why. The explain model answers call the sim's numbers model values.
- Scope: within the FY1 central contents (measuring, reliability, SI). Rounding to one or two significant figures is used the same way throughout.
- LIGO caption: arm-length changes of ~10⁻¹⁸ m, much smaller than a nucleus. Correct.
