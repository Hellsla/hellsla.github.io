VERDICT: PASS
CONTENT-HASH: 55b5a0bfd2d16188

## Blocking
None.

## Polish
- fy3-k3 text: "a lightly moving piston" reads oddly; "a freely moving, light piston" or "a frictionless piston" is clearer (friction is negligible is stated anyway).
- fy3-k5a: "when water at $115$ degrees starts to flow" would read better as "$115\,{}^\circ\text{C}$ water".
- fy3-k1 (a): "A measuring device" could be "An instrument" (minor).
- Answer names "pumppu" and "oljy" (k7e) stay Finnish; they are internal keys identical to the Finnish original, so harmless. The solution headings "Yleisiä virheitä" and "Hyväksytään myös" are also kept on purpose because practice.py requires them.

## Checked
- The English tasks.json has the same structure as the Finnish original: 7 tasks, choose 2 of 4 in part 2 and 1 of 2 in part 3, 70 p, the same points, tags, links and skills. Every numeric token matches the original except the decimal comma, which is now a point. A regex flag on k7e was a false alarm.
- Choice answer indices and the distractors with their misconceptions are unchanged. The k1 options keep the same order as the Finnish.
- I recomputed the key answers: weight 4.05 N, p = 130.4 kPa, n = 0.0535 mol, ΔU = 66 J, uncertainty of efficiency 45.6–50.1 %, absolute zero −282 °C for the shifted ruler, 284 and 296 kg CO2, saving 748 kWh and 112 €, payback about 80 years. All are consistent with the stated answers.
- The four figure descriptions in figures.json are translated faithfully, give the data and do not reveal the answers. Solutions mirror the Finnish (508 lines each).
- No Finnish leakage in the exam text. The wording of the criteria is observable and the same as the original.
- Delta check (task 88.4b, fy3-k5 d): the diff against the base branch shows only three changes: Substitution 51.8 m, Answer 'at most about 51 m', rubric units_precision 'h ≈ 51.8 m, at most about 51 m', all with LaTeX units. h = 481000/(947·9.81) = 51.78 m; at 52 m the pressure is 167 kPa < 169 kPa, so rounding down is right. The Reasonableness line (35 m + about 17 m, 156 kPa gives 16.8 m) is still compatible. No other mention contradicts it. practice.py check FY3/koe is OK.
