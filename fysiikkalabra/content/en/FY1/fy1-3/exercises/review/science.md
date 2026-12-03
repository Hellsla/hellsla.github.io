VERDICT: PASS
CONTENT-HASH: 79c2e65a6cd6b546

## Blocking

## Polish
- lessons/FY1/fy1-3/answers.py:39 — The comment still ends "-> −1,7 %", but the solution now gives −2 % as the answer and −1.7 % as also accepted. The value it computes (−1.714) is right. — Change the comment's ending to "-> −2 % (−1,7 % hyväksytään)" so it matches solutions.md:117.

## Checked
- Recomputed in one script from the task text: Δt_sys = 0.12 s − 0.18 s = −0.06 s, t_true = 3.44 s + 0.06 s = 3.50 s, ε = −1.714 %. This matches answers.py and exercises.json:331 (`answer` −1.714).
- New rounding reason (solutions.md:117): the limiting datum is the difference −0.06 s, which has one significant figure, so −2 % is justified. Two figures (−1.7 %) are also accepted. This resolves my previous Polish item.
- Tolerance 0.3 is relative (templates/virhe.js: max(0.02, tol)·|target|). It accepts [−2.23, −1.20]: −2 and −1.7 pass, and so does −1.744 (the near-miss −0.06/3.44, an acceptable minor slip).
- Tolerance 0.3 rejects the wrong models: the wrong sign (+1.714), powers of ten (−17.14, −0.171), the start delay alone (−0.18/3.50 = −5.14 %) and the delays added together (−0.30/3.50 = −8.57 %).
- The sign explanation and the reasonableness check (3.50 s → 3.44 s; 0.06 : 3.5 ≈ 0.017) are unchanged and consistent with −2 %.
- Hash 79c2e65a6cd6b546 (--exercises --lang en) is the same at the start and the end.
