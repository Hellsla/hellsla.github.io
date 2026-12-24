# Science review: content/en/units/fy9-kokeellisuus/kalvot.json

VERDICT: PASS (no blocking findings; three optional wording changes)

## Recomputed
- Mean 71.35/5 = 14.27 s; half the range (14.35 - 14.19)/2 = 0.08 s; relative uncertainty 0.561 % -> 0.6 %
- T = 1.427 s; g = 4 pi^2 * 0.505 / 1.427^2 = 9.7905 -> 9.79 m/s^2 (uncertainty from the time alone about 0.11, so 9.81 agrees)
- Mistake 3: interval 9.4...10.0 contains 9.81; difference 0.11 < 0.3
- Intercept figure: 85 g at V = 0, slope (295 - 85)/210 = 1.0 g/cm^3 = density of water
- Pendulum, times and interval figures agree with the text; decimal points are correct in all 15 renders

## Checked
- All 15 slides, notes and figure labels against the Finnish: no change of meaning. "Ten full swings" is clearer than the Finnish and right for T = t/10.
- Exactly one correct option on the prediction slide.
- Error types, resolution, slope reading, "supports, does not prove": agree with the accepted unit text and guardrails; half the range is not called the uncertainty of the mean.
- Sim fy1-4: data set menu, slope and constant-term sliders, calculated best-fit line. Title and notes match what it offers. Its data set 2 (liquid in a measuring cylinder) has a non-zero constant term, as on slide "leikkaus".

## Optional changes
1. Polish, `simulaatio` (title). Sim label and accepted unit say "constant term" (Finnish: vakiotermi).
   - Current: What do the slope and the intercept tell?
   - Proposed: What do the slope and the constant term tell you?
   Same slide, notes:
   - Current: Ask what the slope and the intercept mean in this experiment.
   - Proposed: Ask what the slope and the constant term (the intercept) mean in this experiment.
2. Polish, `leikkaus`. Finnish asks what is concluded.
   - Current: What follows?
   - Proposed: What can you conclude?
3. Polish, `ennuste`. The unit and the sim both say "trolley"; "cart" appears nowhere in the unit.
   - Current: A group times a cart five times and calculates the mean.
   - Proposed: A group times a trolley five times and calculates the mean.
