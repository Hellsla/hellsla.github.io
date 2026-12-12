VERDICT: PASS
CONTENT-HASH: b90f42df338c94d4

## Blocking

## Polish

## Checked
- Delta: Prediction 1 now `layout: figures` with four option figures. The correct option and its feedback (40° → 28.9°, recomputed from 1.00 sin 40° = 1.33 sin α₂) are unchanged.
- New distractor "reflected back into the air and does not enter the water": it is really wrong. Its feedback is right: some light is reflected at β = α₁, but most enters (the unpolarised Fresnel R is about 2.4 % at 40°, as the sim and the earlier review give), and total reflection is impossible going from air into water, because it needs a ray from the optically denser to the less dense material. Exactly one option stays correct.
- opt-ray-toward/straight/away/reflect (figures.py `_opt_ray`): the incident ray is at 40° from the normal in each. The continuing ray is drawn at Snell's 28.9° into the water, 40° straight on, 58° (away from the normal) and 40° mirrored into the air. Each matches its option text and its description. No figure gives away the verdict.
- virhe option text "There is no error in the calculation …" changes only the wording. Its feedback (angles measured from the normal; 60° → 40.6°) is still right.
- Hash the same at start and end.
