VERDICT: PASS
CONTENT-HASH: 6cb35050ad218c45

## Blocking
(none)

## Polish
- lesson.md "Linear model" and "Formula: Uniform motion" — $v$ is called "speed" in the formula legend and in the `kaavat` name ("average speed"), but the paragraph above lets $v<0$ and says speed is $|v|$; a first-time student meets two meanings of $v$ — say once "$v$ is the velocity along the line (its sign is the direction); the examples use $v>0$", or keep the negative-slope case out of the formula legend.
- inquiry.json ennuste-1 — option "cuts the $s$-axis at $s>0$" is contradicted by the prompt itself (the cart "starts from the zero point"), so it is not a real rival; a better distractor is a line through the origin with the wrong steepness (for example slope 1 m/s, the speed read as per two seconds). Prediction 1 is also nearly given away by its own wording ("moves uniformly").
- inquiry.json koe-1 — the sim only evaluates $s=vt$, so the experiment confirms the arithmetic; what the student actually discovers is the constant $s:t$. The "aineisto" task (noisy, $s_0\approx0.4\,\text{m}$) is the one that carries the physics, and it is good; keep it in the core path.
- Simulation at 390 px (capture #2): the graph axes run to 60 m and 10 s while typical values reach 20 m, so the line stays low and the canvas is small; consider scaling the $s$-axis to the chosen motion.
- harjoitukset text — the lead line names "calculating the distance of the Voyager 2 probe" (the worked example); keep Level 3 from repeating the example.

## Checked
- Learning path: retrieval of the slope (fy1-4) -> two predictions -> sim -> theory -> staged example; answers the Miksi question and covers the slot's goals (graph model, linear model, $s=vt$) and no more.
- Prediction 2 ($s$ vs $\Delta s$) is a real, arguable misconception; every wrong option's feedback repairs it with numbers.
- Experiments lock $s_0$, $v$ and vary $t$; the table gives the $s:t$ vs $\Delta s:t$ contrast that can refute prediction 2.
- Worked example: seven stages, one step each, Voyager 2 as $s=s_0+vt$, units converted in two steps, comparison with JPL honest about the 1 AU limit.
- Find-the-error, transfer task with three hints and mistake values (1092, 270), checks 1-3, exit ticket test the core idea.
- Figures (hero, motion, graph, prediction options) legible at 390 px, colour not alone, captions and descriptions give no answer away.
- Sim text behind Käyttöohje, Mallin oletukset, Laskennan selitys; workload about one lesson.
- Exercises not judged (separate set).
