VERDICT: FAIL
CONTENT-HASH: 8062d0ea1d1ff046

## Blocking
- lesson.md:37 — **B, Major.** "Mittaukset kärryllä paljastavat …" presents the "kuvaaja" points as measurements. They are the simulation's model values (figures.py `kuvaaja`) and lie exactly on lines through the origin. Guardrails: say whether data are measured, simulated or calculated; real points usually miss the line. The student may think real cart data fall exactly on a line. Fix: "Simulaation mallin arvot kärrylle paljastavat …".

## Polish
- lesson.md:234 — Minor. "kappale kiihtyy kokonaisvoiman suuntaan": line 124 uses "kiihtyy" for speeding up, so this can be read wrongly for slowing bodies. Suggest "sen kiihtyvyys osoittaa kokonaisvoiman suuntaan".
- inquiry.json:18 — Minor (C). The hook says "moottori vetää yhtä suurella voimalla", but the theory names the road's push on the tyres. Suggest "vetävä voima on yhtä suuri".

## Checked
- Worked example: G = 4708,8 N, a = 1,023 → 1,02 m/s² up. Three significant figures are justified. T/G = 1,104 supports the ≈10 % check. The wrong-path values 10,8 and ≈9,8 m/s² are right.
- One script recomputed every lesson-answers.py value: siirto 7000 N with mistakes 25 200 / 5,0 / 13 734; check-2 1,0 with mistakes 1,67 / 2,33; check-3 N ≈ 11,8 N, a ≈ 1,67; ΣF = 40 N. All agree.
- kuvaaja: the six points and the dashed readings at 2 N are to scale.
- Force diagrams (kokonaisvoima, nosturi, esimerkki, valitse a–d, malli-kirja): every force has a cause, and directions and lengths are right. No third-law pairs; v and a are off the body. Each distractor has one error (b T = G, c T < G, d invented F) and its feedback names it.
- Sim: ΣF_x = ±F, a = F/m, and the fitted slope is exact. At their settings exp-1 to exp-3 never stop early at a track end; in exp-3 v ends at −0,5 m/s, so the reversal shows. simState gives sumFx, a, m and v. The locks isolate F, m and the pull direction.
- Predictions 1–3 and the exp-3 question: exactly one option is correct in each, and the feedback numbers match the model.
- kertaus, check-1 and the exit ticket (4×; T < G; 1 N = 1 kg·m/s²) are correct.
- The model boxes state the assumptions: no friction, no air resistance, constant force, one scale.

## Scores
- 1 Physics and mathematical correctness: **4**. All physics and numbers are right; the one finding is data labelling.
- 6 (physics of models and data): **3**. The theory presents idealised model points as measurements.
