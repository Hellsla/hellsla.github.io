VERDICT: PASS
CONTENT-HASH: 68c17b52afd1e4c5

## Blocking
(none)

## Polish
- inquiry.json ennuste-2 prompt — "mittalasin ja nesteen yhteismassa" already gives away the tyhjän lasin massa; the wrong options need only the first-point and m = 0 ideas. Fix: say "mittalasin ja nesteen massa" and let the student decide what the intercept stands for.
- inquiry.json ennuste-1 / virhe — the correct option is the longest and echoes the lesson's own definition ("molemmin puolin on pisteitä"), so a test-wise student can pick it without reading the figures. Fix: shorten it, lengthen the distractors to a similar length.
- inquiry.json esimerkki, siirto, tarkistus-2 — the kettle example, the plant task and the hiking task all solve t = (y - b)/k from two line points; the transfer step adds little. Fix: make siirto or tarkistus-2 read b or a unit from a graph, or keep siirto optional (it already is).
- lesson.md pysahdy 2 — "kuormituksen x arvoilla" is vague (what load?) and the question cannot be argued before the answer. Fix: use a concrete context such as a spring's extension.
- inquiry.json koe-3 — b is locked at 80 °C, so the student cannot reach the real best fit; the pattern still shows, but the model answer's "pienin d 5,8" is the d for b = 80 only. Fix: add "kun b = 80" to the choice prompt.

## Checked
- Path: hook, retrieval, two committed predictions, sim with three experiments, theory, staged 7-step example, error-spotting, graph reading, exit ticket; covers all three slot goals and no more.
- Predictions are refutable: koe-1 varies only k, koe-2 only b, with d as the measurement; wrong-option feedback cites example data and repairs the misconception (polyline, single-point fit, b = 0).
- Koe 3 shows that a small d does not prove a fit; the pattern in the residuals does. This is a good conclusion for a model-limits goal.
- Sim at 390 and 1280 px (captures): controls legible, text behind Käyttöohje/Mallin oletukset/Laskennan selitys, sim beside experiments on wide screen; the locked controls are labelled "(vakio)".
- Ennuste-1 figures are legible at 390 px and each shows one error; the correct option is not coloured differently.
- Kettle example data and the 1 °C scatter claim agree (max residual 0,8 °C); every step has one idea.
- Worked solutions follow the seven steps with symbols first; the mistakes (origin division, swapped k and b) are real.
- Exit ticket tests the equation from two points and the meaning of b (proportionality); it is the core of the lesson.
- Finnish and number+unit LaTeX read correctly; no wrong term. Workload is about one lesson (extras are optional).
