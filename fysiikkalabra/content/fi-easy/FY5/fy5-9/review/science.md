VERDICT: PASS
CONTENT-HASH: 48e2e58aae7903b4

## Blocking

## Polish
- inquiry.json:507 — "Kellon tarkkuus on 0,01 s": the smallest displayed step is the *resoluutio* (as the Finnish says), and the guardrails keep it apart from accuracy — write "Kello näyttää ajan 0,01 s:n välein (resoluutio)".
- inquiry.json:103 — the pendulum's orange arrow is the total acceleration, so at the lowest point it points up along the string, while `calc` names only the tangential one (also in the Finnish) — add to `howto` that it includes normaalikiihtyvyys.
- lesson.md:76 — T = 2π√(m/k) assumes a spring much lighter than the body; not stated at the formula (also in the Finnish) — add it in one short sentence.
- lesson.md:146 — ½mv² + ½kx² with x from equilibrium is the horizontal case (also in the Finnish) — add "vaakasuoralla alustalla".

## Checked
- Every changed sentence of lesson.md, and the inquiry's prompts, feedback and models, read against the Finnish: same physics, conditions and causes; the added definition of tasapainoasema is right.
- Script comparison: no number, formula or unit in the three text files differs from the Finnish.
- Recomputed: example 24,67 N/m; T = 2,004 ± 0,02 s; g = 9,830 (9,64–10,03) m/s²; astronaut 73,76 kg; graph 61,69 N/m; every mistake value.
- Large angles by own quadrature: 2,007, 2,010, 2,021, 2,069 and 2,153 s; ratios 1,002, 1,008, 1,031 and 1,073.
- Small-angle condition stated at the formula, in the summary, feedback and conclusion.
- Pendulum diagram: only G and S are forces, components dashed, S = G_n at the turning point; drawings identical to the Finnish.
- Simulation code read: T is measured from the integrated motion; pendulum equation exact. Not run here (no build); one capture of the Finnish page seen.
- Experiments 1–5 isolate the varied parameter; values fit the sliders.
- Same single correct option as the Finnish in all choice tasks.
- Exercise set not judged.
