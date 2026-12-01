VERDICT: PASS
CONTENT-HASH: 23d1296357805336

## Blocking

## Polish
- inquiry.json:382 (ennuste-2 prompt) — the plank's length ($4{,}0\,\text{m}$) is not given, though the third option's feedback argues from "lankun pää on vasta kohdassa $4{,}0\,\text{m}$" — add the length to the prompt (Minor).
- lesson.md:211 (Yhteinen painopiste) — the formula carries the MAFY name *massakeskipiste* while the text says *painopiste* throughout; one clause ("tasaisessa painovoimakentässä painopiste on massakeskipiste") would join the two (Minor, C-level otherwise).
- inquiry.json:641 (siirto, Järkevyys) — "lähes kaksi kertaa hyppääjän paino, koska hyppääjän varsi … on yli puolitoistakertainen" names only part of the cause ($2{,}50/1{,}50 = 1{,}67$; the board's own moment gives the rest, $1{,}83$ in all); mention the board's share (Minor).

## Checked
- One script recomputed every number (worked example 392,4/196,2 N; koe-1 98,1/78,5/117,7/49,1/147,2 N; koe-2 N1 at 3,0–3,6 m incl. 47 N at 3,2 m, 0 at 3,5 m, x_pp 3,0 m; virhe 78,5/117,7 N; siirto 1079 N and mistakes 1962/981/883; check 2 294 N, mistakes 188/235; kertaus 40 Nm, 62,5; pysähdy 3/4, 1/4); all agree with lesson-answers.py and the texts.
- Moment signs: N1 clockwise / N2 anticlockwise about the CoM, example about A, sim about support 1, seesaw clockwise positive: all consistent with their figures.
- kaatuu figure measured: tall box's plumb point ≈0,08 m outside the lower edge, low box's ≈0,13 m inside, as tan 30° vs b/h predicts; tipping arrow turns about the lower edge.
- komponentit: F cos α through the hinge, F sin α · r — right; pari figure is a true couple (ΣF = 0, ΣM ≠ 0).
- Force diagrams (lankku, hirsi, virhe, lauta-voimat, keinu-voimat): right object, interactions, directions and lengths; bolt pulls down; diver's/child's force is a contact force equal to the weight at rest; virhe shows only the intended error.
- Sim code implements ΣF = 0, ΣM = 0 with push-only supports; readout at default (261,6/130,8 N) checked; simState gives N1, N2, xpp, kaatuu at both experiments' settings; locked parameters isolate the varied one.
- Every prediction/check has exactly one correct option; each distractor's feedback names the right physics.
- Model answers (johtopäätös, piirrä, tarkistus-3) and exit ticket match the theory; model values called model values.
- Scope: static equilibrium, components only for perpendicular arm, no rotational dynamics — inside FY5 and its täsmennys.

## Scores
- Dimension 1 (physics correctness): 5 — no errors or missing conditions found; numbers, signs and figures verified independently.
- Dimension 6 physics (internal consistency): 5 — theory, summary, sim, feedback, model answers and exit ticket state the same two conditions and the same tipping criterion.
- Findings: three Minor polish items, none A or B.
