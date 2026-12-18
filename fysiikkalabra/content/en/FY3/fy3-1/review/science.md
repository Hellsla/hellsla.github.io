VERDICT: PASS
CONTENT-HASH: 2977bcbdb1f67183

## Blocking

## Polish
- lesson.md:181: "The Moon is a much smaller celestial body than the Earth … so the astronaut weighs less" gives size as the cause, but a smaller, denser body can have a larger g. "much less massive" would be better. This is level C and still open from round 1.

## Checked
- Delta scope: the diff only removes two self-assessment criteria in inquiry.json. No number, formula, option, feedback or model answer changed.
- johtopaatos: I dropped the criterion "distinguished the values calculated by the simulation from measurements". The prompt asks only about G/m, mass against place, and what a force meter measures, so the criteria now ask only what the task asks (guardrail 7). The model answer still calls the simulation's values model values (G = mg) and says a spring calibrated with weights is the experimental check. The physics is unchanged and right.
- The three remaining johtopaatos criteria match the model answer. G/m = 9.81 m/s² on Earth, mass constant at 10 kg, 1.62 and 24.8 m/s² for the other places: these are the MAFY values I recomputed in round 1.
- check-3: I dropped the criterion "a force meter measures weight, not mass". The prompt asks for mass, weight, interaction and units. It does not ask about the force meter, so the removal makes the criteria fit the prompt better. This also settles my round-1 polish point about "force meter shows the weight" in check-3 criterion 4.
- The three remaining check-3 criteria (mass in kg and constant; weight as a force in N, as the strength of the interaction; G = mg with the Moon's g about 1/6 of Earth's) match the model answer. 1.62/9.81 = 0.165 ≈ 1/6, and the model answer's spring extension of one sixth matches the stated proportional spring model.
- Internal consistency: the remaining criteria say the same thing as the theory and the glossary. Mass is the same everywhere, weight is G = mg in newtons, and force is the measure of interaction. No criterion now asks for anything outside its prompt.
- Hash 2977bcbdb1f67183 (--lang en) at start and end.
