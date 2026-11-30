VERDICT: FAIL
CONTENT-HASH: 20119961735317af

## Blocking
- lesson.md:101 (Key idea, first paragraph) — one paragraph of about 230 words holds five ideas: the definition of U, temperature versus U, melting, state change, and the amount of substance. This breaks the 120-word rule and is a wall of text on the page that introduces the lesson's central concept. — Split it under short subheadings (what U is; temperature is not U; U depends on the amount), each with one idea.
- inquiry.json:329-332 (koe-1, koe-2 `initial`) — The English page shows "Initial state: piston speed = hidas, walls = eristetty" (capture #33), while the dropdowns say "slow" and "insulated". A student cannot match the Finnish values to the controls, so the set-up instruction is unclear. — Show the value labels of the control (slow, insulated) in the Alkutila and Vakiona rows, by a shared mapping or the en labels.

## Polish
- inquiry.json:304 — "the gas warms more the time more work is done" — "the gas warms more the more work is done".
- check-3 and siirto say "the same work" for a fast and a slow pump stroke. In the simulation, a fast push does more work (19.1 J versus 13.1 J), and Experiment 1 concludes that speed matters only through the work. The two causal stories (work versus time to leak heat) can clash for a student. One sentence in check-3's model answer, or in the reflect prompt, that separates the insulated sim from a real pump would repair it.
- pred-2, option "number of pushes" — This is an odd distractor, because the piston makes one push and no student would hold the idea. Replace it with a real misconception, such as "the faster push heats because of friction".
- pred-2's correct option states ΔU = W in its own text, so the prediction partly hands over the law. Consider "the work done on the gas" without the equation.
- The hook's valve cooling is raised but answered only in reflect (optional) and check-1. Say so in the required path, or make the reflect prompt non-optional.

## Checked
- Learning path: prior work and Joule's experiment, then pump, heat versus work, then ΔU = Q + W. This matches the slot goals and goes no further.
- The hook is answered only after commitment; the pump is used throughout.
- Pred-1 gives three competing explanations (Aino, Bea, Cem) and koe-2 can refute two of them with the pressure and T readings; each option's feedback names the evidence.
- Pred-2 with koe-1 is refutable. Variables are controlled (walls locked, speed varied).
- The simulation is legible at 390 and 1280 px, and the text is behind closed boxes. The bars give a meaningful Q, W, ΔU picture.
- Figures: the energy-balance figure is clear (arrows with labels, sign rule) and the work-sign figure supports the sign convention; colour is not alone.
- The worked example has seven stages, one step each, with a limiting-case reasonableness check.
- Find the error, siirto (hints, mistakes) and check-2 (numeric) are sound; the common-mistake values match real errors.
- The exit ticket tests sign and isolated system, the core ideas.
- Exercises were not judged (reviewed apart). Finnish was not judged (en run).
