VERDICT: PASS
CONTENT-HASH: 7eca01cc6a2ac2d9

## Blocking

## Polish
- inquiry.json:277 (exp-3 solution, Periaate) — "Kärry on levossa, joten jousta venyttävä voima on yhtä suuri kuin jousen voiman suuruus" names the wrong reason. The two are a Newton III pair, so they are equal whether or not the cart is at rest. Rest only makes the hand's force equal to them. — Write "Newtonin kolmannen lain mukaan kärry vetää jousta yhtä suurella voimalla" (as in lesson.md:207 and the worked example). Minor, causality.
- inquiry.json:356 (mittaus, Järkevyys) — "sen mittausvirhe on suhteessa suurin" claims the size of an unknown signed error (guardrails: mittausvirhe ≠ mittausepävarmuus). — Write "sen suhteellinen mittausepävarmuus on suurin". Minor, definitions.
- exit-ticket.json:3 — "Jousi A on jäykempi kuin jousi B" reuses the simulation's letters, but in the simulation A (20 N/m) is softer than B (50 N/m). A student who remembers the simulation reads a contradiction. — Use other letters or names (for example "jousi 1 / jousi 2"). Minor, consistency.
- inquiry.json:507, 510 (check-3 criterion and model) — The same symbol $x$ names the axis ("x osoittaa vetosuuntaan", the "$x$:" equation label) and the extension in $kx - F_\mu = 0$, $x = 0{,}15\,\text{m}$. — Label the axis equation differently or call the extension $\Delta l$ in this task. Minor.
- lesson.md:120 (pysähdy) — The answer "Puristunut" depends on the spring's fixed end being on the negative side, which is the setup of the Ydinajatus figure. The question does not restate it. — Add "Kuvan kärry:" or "seinä vasemmalla". Minor (C at most).

## Checked
- One script recomputed every number in the inquiry, theory, example and exit ticket with my own formulas (k = 20/50/80 N/m: F, F_v, E_p, k_C = 80 N/m; slope 40 N/m; fish example k = 392,4 N/m, E_p = 0,1766 J; pinball v = 3,354 m/s and all three mistake values; check-2 +10 N; check-3 0,15 m and 58,9 N; exit 1,0 J). All agree with lesson-answers.py.
- Mittaus data: least-squares fit through the origin gives 29,95 N/m, a free fit 29,98 N/m with intercept −0,002 N, and single points give 28,9–30,7 N/m. The answer of 30 N/m and the 7 % tolerance fit the data. The distractor values 0,30 and 3,06 are right.
- kulmakerroin figure, measured from pixel coordinates: it is to scale, the line has a slope of 40 N/m, and the circled points are (0,025; 1,0) and (0,100; 4,0). pinta-ala: 2x and 2kx are drawn at twice x and kx.
- The force diagrams are right. Example: G and F are the same length. virhe: F₂ is the Newton III partner, and it is the only error. malli-laatikko: four forces, N = G, F = F_μ, and v drawn apart.
- sim.js implements F = −kx, F_k = kx, F_v = kx and E_p = ½kx². The arrow directions (pull or push) are right for both signs of x. simState carries F, Fk, Fv and Ep. Each experiment's setup isolates its varied quantity. JavaScript gives 0,0625.toFixed(3) = 0,063.
- The model's conditions are stated: "ei liikaa" (proportional limit), the origin at the rest length, rest length = equilibrium only for a horizontal spring, slow stretching for the work, and a massless plunger with no friction in the transfer task.
- Every prediction and check has exactly one correct option, and each distractor's feedback is correct physics.
- Scope: harmonic force and spring E_p (FY5 central contents). No ω.

## Scores
- 1 Physics and mathematical correctness: 5. Every number is right when recomputed, the conditions are stated and the figures are to scale. Only Minor wording points remain.
- 6 Experimental reasoning (physics): 4. The fit is through the origin with a physical reason and the slope is read from the fitted line. One "mittausvirhe" is misused.

Severities: all five Polish items are Minor. There is no Critical or Major finding.
