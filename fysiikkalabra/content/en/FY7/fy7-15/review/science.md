VERDICT: PASS
CONTENT-HASH: 04c5b36cb19eeb64

## Blocking

## Polish
- inquiry.json Prediction 2, the correct option and the opt-kierto-cos2 description ("slowly at first and then faster"): cos²θ falls fastest at 45° and flattens again towards 90°. The figure draws the exact curve, so it shows this correctly, while the words stop at "then faster". This is a fair simplification (C) and not an error. Optionally: "slowly at first, fastest in the middle, and at 90° no light passes through".

## Checked
- Delta: Prediction 2 now `layout: figures` with one graph per option. The texts, the correct flag and the feedback are unchanged.
- Recomputed with Malus's law after an ideal first film, I/I₀ = ½ cos²θ: 50.0 % at 0°, 46.7 % at 15°, 37.5 % at 30°, 12.5 % at 60° and 0 % at 90°. A steady decrease would give 33.3 % at 30°. Every feedback number is right, and exactly one option is correct.
- opt-kierto-linear/cos2/const/step (figures.py `_opt_kierto`, axes I : I₁ from 0 to 1 and θ from 0 to 90°): the straight line to 0, the exact cos²θ (91 points), the constant 1 and the immediate drop to ½ each match their option text and description. I₁ is defined as the intensity after the first film, consistent with the 50 % of the lamp in the feedback.
- No figure reveals the verdict beyond its own option. The step option's feedback is right that the halving belongs to the first film, where the unpolarised light arrives.
- Scope: Malus's law is used here only to produce model values, as in the version passed earlier (extension per the scope note).
- Hash the same at start and end.
