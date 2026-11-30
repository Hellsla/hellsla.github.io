VERDICT: FAIL
CONTENT-HASH: 8062d0ea1d1ff046

## Blocking
- lesson.md:37 — **B, Major.** "Mittaukset kärryllä paljastavat …": the "kuvaaja" figure has six points lying exactly on two lines through the origin. They are the simulation's model values (figures.py `kuvaaja` docstring: "model values of the simulation"), but the text presents them as measurements. Guardrails "Showing uncertainty" ("say whether each number is measured, simulated or calculated") and "Fits" (real points usually do not lie exactly on one line). The student is left thinking real cart data fall exactly on a line. Fix: label the data, e.g. "Simulaation mallin arvot kärrylle paljastavat …" or "Kuvaajan pisteet ovat mallin arvoja: …", in as few words as possible.

## Polish
- lesson.md:234 — Minor. "kappale kiihtyy kokonaisvoiman suuntaan": the lesson uses "kiihtyy" for "speeds up" (line 124: "kiihtyy, hidastuu tai kääntyy"), so this line can read as "speeds up in the direction of ΣF", which is wrong for a body that is slowing down. Suggest "sen kiihtyvyys osoittaa kokonaisvoiman suuntaan".
- inquiry.json:18 (hook) — Minor, C. "moottori vetää yhtä suurella voimalla": the theory correctly says the road pushes the tyres (lesson.md, Massa vastustaa). Could say "vetävä voima on yhtä suuri" so the hook does not name the engine as the external force.

## Checked
- Worked example recomputed: G = 4708,8 N, a = 1,023 → 1,02 m/s² upward. Three significant figures are justified. T/G = 1,104 supports the "≈10 %" check. Both wrong-path values (10,8 and ≈ 9,8 m/s²) are right. The solution is symbolic first.
- One script recomputed every lesson-answers.py number (siirto 7000 N and its mistakes 25 200 / 5,0 / 13 734; check-2 1,0 and its mistakes 1,67 / 2,33; check-3 N ≈ 11,8 N, a ≈ 1,67; fig ΣF = 40 N). All agree.
- kuvaaja pixel geometry: all six points and both dashed readings at 2 N are to scale.
- Force diagrams (kokonaisvoima, nosturi, esimerkki, valitse a–d, malli-kirja): forces have causes, directions and relative lengths are right, and there are no third-law pairs on one diagram. v and a are off the body and in their own colours. Each distractor has exactly one error (b T = G, c T < G, d an invented F with T > G + F still) and its feedback names that error.
- Simulation: ΣF_x = ±F, a = F/m, exact samples so the fitted slope equals the model value. Run-end logic: exp-1, exp-2 and exp-3 never hit the track ends early at their set values (exp-3 with the pull to the left: v ends at −0,5 m/s, so the reversal is visible). simState gives sumFx, a, m and v. The locked variables isolate F, m and the pull direction.
- Predictions 1–3 and the exp-3 question: exactly one option is correct in each, and the feedback numbers match the model.
- check-1, kertaus and the exit ticket (4×; T < G while decelerating upward; 1 N = 1 kg·m/s²) are correct.
- The model boxes state no friction, no air resistance, a constant force and one scale.

## Scores
- 1 Physics and mathematical correctness: **4**. Every number, law and diagram is right. The one finding is data labelling, not physics taught wrong.
- 6 (physics: models and data): **3**. The sim boxes call their values model values, but the theory paragraph presents idealised model points as measurements.
