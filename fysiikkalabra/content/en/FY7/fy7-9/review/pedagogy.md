VERDICT: FAIL
CONTENT-HASH: e7b1d5a9635adad7

## Blocking
- inquiry.json ennuste-huippu, option figures fy7-9/opt-peak-half and opt-peak-quarter (captures fy7-9-stage-ennusta-390-1.png) — in the "halved" (correct) and "quarter" pictures the 6000 K curve is drawn LOWER than the dashed 3000 K curve. Only the "peak stays, curve rises" picture draws the hotter curve higher. A student comparing the pictures learns that a hotter body radiates less, and that a shifted peak goes with a lower peak, which contradicts the lesson's own statement ("a hotter black body radiates more at every wavelength") and the theory figure `curves`. The pictures also make the answer a matter of "which has the right shape" instead of where the peak is. Fix: draw the 6000 K curve above the 3000 K curve in every option (peak position the only thing that differs; for the "taller" option also keep the position), same y-scale, so only the wavelength of the peak decides. Teacher re-approval of the changed figures is needed.

## Polish
- inquiry.json ennuste-huippu — the options' pictures carry no numbers on the axes ($\lambda_0$ only); once the heights are fixed, mark "$\lambda_0$" and "$\lambda_0 : 2$" so "halved" and "quarter" can be told apart by position.
- inquiry.json koe-2 — with `min` 2 the table can hold room temperature and one hot row; the prompt asks for a row between 600 and 900 K, so it works, but state in the intro that the colour of the glow is read from the Readings row, not guessed.
- inquiry.json siirto — answer 1072.08 shows more figures than the data (3); harmless because of the tolerance.

## Checked
- Opening question (colour of the glow; thermal camera) is answered by Wien's law and the infrared-peak result; the slot's goals are covered with no extra.
- Prediction 2 (room-temperature stone) has three real misconceptions as options; the experiment can refute it (peak at 9.7 µm, visible share under 0.01 %).
- Experiments: koe-1 varies only T with range locked and asks for $\lambda_\text{max}T$ per row, so the constant emerges from the model's curve (peak found numerically, not from Wien's law).
- Find-the-error targets the Celsius/kelvin slip; transfer task (incandescent lamp) has three hints and two mistake values.
- Worked example is staged in seven steps; solutions are symbolic first.
- Exit ticket tests the core idea (order of wavelength; inverse proportionality).
- Phone: figures 274 px wide, labels legible at 390 px.
