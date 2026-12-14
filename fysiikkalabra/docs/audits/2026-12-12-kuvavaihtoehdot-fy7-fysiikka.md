VERDICT: FAIL

Physics review of the new picture options in FY7 (work queue 61.7), branch `claude/61-7-kuvavaihtoehdot-fy7`, 2026-12-12.
What I checked: the option functions in `lessons/FY7/<id>/figures.py`, rendered in Chromium, against the task and option texts in `content/fi/FY7/<id>/inquiry.json` or `exercises/exercises.json`. For fy7-10 ennuste-1 I also read the fi, en and fi-easy texts. Every number was recomputed with my own formulas.

## Blocking

- **fy7-10 ennuste-1, `opt-ray-reflect` (A: an error).** The reflected ray goes back along the incoming ray, up and to the left, and its arrow points back towards the laser. In `_opt_ray`, `s = -1` for `"reflect"` gives `ex = cx - 110·sin 40°`, which is on the incident side. The law of reflection puts the reflected ray on the other side of the normal, up and to the right. The caption says "heijastuu pinnasta oikealle ylös" and the feedback says "heijastuskulma on yhtä suuri kuin tulokulma", so both contradict the picture. What the figure shows is retroreflection. Fix: for the reflect case, take `ex = cx + 110·sin a2`, `ey = cy - 110·cos a2`.

## Major

- **fy7-9 ennuste-huippu, `opt-peak-half` (the correct option), and also `-double` and `-quarter` (B: true only under an unstated condition).** The 6000 K curve has the same peak height as the 3000 K curve and is narrower. As a result it lies below the 3000 K curve at every wavelength above about 0.72 λ₀, which is most of the graph.
  - The caption's "korkeuksia ei ole piirretty mittakaavassa" excuses unequal heights, but it does not excuse the curves crossing. The picture says the hotter body radiates less at long wavelengths, which is wrong: a Planck curve lies above the cooler one at every λ.
  - The correct option's picture also contradicts the feedback of the "taller" distractor, "Käyrä nousee, mutta …" (guardrail 6, internal consistency).
  - The crossing cannot be avoided by a moderate height. With the shape kept, the shifted curve stays above only when its peak is at least about 16 times the original (the true ratio is 32). I computed the first crossing: h = 1.8 → 0.88 λ₀, h = 3 → 1.10 λ₀, h = 5 → 1.47 λ₀.
  - Fix: either draw the shifted curves clearly taller with the peak clipped by an axis break (and still taller than the "taller" option), or draw only the peak position (for example a peak marker on a schematic hump) without the long-wavelength tail.

## Polish

- **fy7-10 ennuste-1, new 4th option (fi, en, fi-easy).** The physics is right: at 40° about 2–3 % is reflected, and total reflection is impossible from air into water. The closing sentence "Ennustetta testataan seuraavassa vaiheessa" is out of place, because this prediction's feedback is shown after koe-1 (`reveal.after`), and the other three feedbacks have no such sentence.
- **fy7-3 ennuste-2.** The curve 1 + (e − 1)x² gives 0.875 at mid-way to the end. A finite solenoid with L = 20 cm and the model's end ratio 0.508 (R ≈ 2 cm) gives about 0.98 there and drops only near the end. The option texts claim only the end value, so this is not wrong. Still, the correct picture undersells "lähes homogeeninen keskiosassa" (from the feedback). A flatter shape such as 1 + (e − 1)x⁴ would be closer.
- **fy7-2 ennuste-2.** The physics is right: v up, B out of the page, so F = qv × B points right, and the proton circles clockwise in the figure as in the simulation. The radii r/2, r, 2r and 4r are to scale. The layout differs from the simulation, though: there the slit and the detector are in the left wall and the proton starts to the right. The caption's "kuten kokeessa" covers only the field. Consider rotating the figure or adjusting the caption.
- **fy7-12 ennuste-kuori.** The leaking panels draw no reflected ray, which is schematic and acceptable for a claim picture. The geometry is right: 30.0° at the end face, 19.75° in the core, 70.25° at the wall, and the cladding leak at 72.6° from the normal by Snell's law.

## Checked, no finding

- **fy7-1 pred-2**
  - With N to the east, the field beside the magnet's middle points from N towards S, that is west. Only `opt-needle-west` shows it.
  - The needle's N half is the pointed red one in every option.
- **fy7-3 tarkistus-1**
  - Current upward is current out of the page in a top view. By the right-hand rule the needles are tangent and counterclockwise. In `opt-wire-ccw` the needles point N at E, W at N, S at W and E at S, which is correct.
  - The cw, radial and all-north distractors are each drawn as their text says.
- **fy7-4-L2-08**
  - With I down and B to the right, I × B points out of the page, towards the viewer. The dot and cross are drawn as named, and the right-hand and F = 0 distractors match their texts.
- **fy7-12-L2-08**
  - The incident ray is at 50.0° from the normal and the critical angle is 48.8°. The reflected ray is at 50° on the other side of the normal.
  - The refracted ray at 75° in the distractor pictures is schematic, as the brief says, and the ray along the surface is horizontal.
- **fy7-14 check-1 and L1-06**
  - The markers sit on the right interfaces: the top surface at A and the bottom surface at B. The correct options are `opt-both` (1.00 → 1.33 → 1.52) and `pick-up` (1.00 → 1.33 → 1.00).
  - The ray in the film uses n = 1.33. The tilt is stated in the caption.
- **fy7-15 ennuste-kierto**
  - The cos² curve is exact. The linear, constant and step options match their texts.
  - The feedback percentages are right: 46.7 % at 15°, 37.5 % at 30°, 12.5 % at 60°, and 33.3 % for the linear option at 30°.
- **fy7-10 `opt-ray-toward`** is at 28.9°, which is Snell's law with n = 1.33.
