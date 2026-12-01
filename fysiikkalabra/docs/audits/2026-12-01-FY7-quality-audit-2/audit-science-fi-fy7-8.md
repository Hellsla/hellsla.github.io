VERDICT: PASS
CONTENT-HASH: 3534ea7a7a6528b4

## Blocking

## Polish
- lesson.md:170 — the photo caption writes the loss as "siirtohäviö $P = RI^2$", but everywhere else in the lesson $P$ is the transmitted power and the loss is $P_\text{h}$ — write $P_\text{h} = RI^2$ (Minor).
- inquiry.json `ennuste-dc` reveal.pending — "Teoriatiivistelmän kohdan Ydinajatus": the stage is now called Teoria — write "Teorian kohdan Ydinajatus" (Minor, naming only).
- lesson.md:184 — "Jälkimmäinen yhtäsuuruus seuraa tehon säilymisestä" does not say that $U_1 I_1 = U_2 I_2$ assumes in-phase current and voltage. Ydinajatus states this ("kun kuorma on resistiivinen"), so this is C, but repeating it in the formula section would keep the two together (Minor).
- inquiry.json `siirto` mistake 2.4 — "johdon jännitehäviö volteissa jaettuna tuhannella" is hard to follow — say "$RI = 2400\,\text{V}$ on jännitehäviö, ei teho" (Minor).
- glossary.json `siirtohäviö` (and `häviö`, line 399) — "muuttuu … lämmöksi ympäristöön" goes against guardrail P1 and the lesson's own wording, "muuttuu johdon sisäenergiaksi, joka siirtyy lämpönä ympäristöön". This is a shared file, not a lesson file: fix it in a glossary pass (A, Minor).

## Checked
- I recomputed every number in lesson-answers.py, the worked example, the pysähdy items, the inquiry and the exit ticket in one script with my own formulas: all 37 values match (1980 turns, 82 A, 9,0 MW, 96/24/6,0/1,5 MW, 720 kW, 0,26 A, 11,5 V, 1/9, 230 V).
- loss-graph (says it is to scale): 12 %, 3,0 % and 0,75 % lie at the right pixels; the curve starts at 70 kV with 24,5 %. R = 6,0 Ω and P = 200 MW match the sim's defaults.
- Transformer: the induction mechanism (changing flux, the same EMF per turn), DC giving 0 V with only a pulse at switching, effective values, a real transformer's losses (winding resistance, eddy currents, laminated core).
- Transmission: $P_\text{h} = RI^2$ with $I = P:U$; the $U^2:R$ misconception is refuted correctly (the voltage drop is $RI$). The two-wire simplification is stated in the theory, the sim's model box and every task. Three-phase $P = \sqrt{3}\,UI\cos\varphi$ is correct, and so is the 1,73 comparison.
- sim.js implements the stated model. `mahdoton` uses $RI \ge U$, which is the same as $P_\text{h} \ge P$. The step-up ratio is $U : 20\,\text{kV}$. simState has U, P, I, Ph and osuus.
- koe-1: only U varies (P and l are locked). U = 50, 100, 200 and 400 kV can all be set (20–400 kV in 10 kV steps). The model answer's numbers are model values.
- Predictions: exactly one correct option each, and every distractor's feedback gives the right reason with the model numbers. The same holds for the virhe item (2,7·10¹⁰ W, 27 kW, 3,0 kV) and check-1.
- `siirto` and `tarkistus-2`: complete solutions, solved symbolically first; every mistake value checks (1 512 500 kW, 0,72, 5,0 A, 95,8 A).
- Grid levels: 400/220/110 kV, 20 kV, and 400 V/230 V. I could not check the Fingrid figure of about 2 % offline; it is sourced.
- Scope stays within FY7 (transformer and energy transmission). There is no self-induction.

## Scores
- 1 Physics and mathematical correctness: 5. The models and their conditions are stated, every number recomputes, and the causal chain is complete.
- 6 Experimental reasoning (physics): 5. The experiment isolates U, the values are called model values, and the sim's limits are stated in its boxes.
- Every finding is Minor; only the glossary item is classed A (P1 wording outside the lesson).
