VERDICT: PASS
CONTENT-HASH: d75de9bbe0ea70cc

Mode: delta review of the one changed line. The rest of the exam was not reviewed again; it rests on the earlier PASS at 05b279ee6a53ec00.

## Blocking
None.

## Polish
Carried from the previous report, in text this delta does not touch:
- fy2-k6: "at 3 o'clock", "at 18 o'clock": "at 3:00", "at 18:00" are clearer.
- fy2-k6 b, c: "the power of wind power": "wind power output".
- fy2-k7 c: "an electric bicycle that goes by the motor": "driven by the motor alone" is clearer.

## Checked
- Extent of the delta: the version at commit b1e4dc5f09 has the hash of the previous PASS (05b279ee6a53ec00). Since then `git diff` shows one changed line, in tasks.json: fy2-k1 j), option 1. solutions.md, answers.py and figures.py are unchanged.
- The change: "pass through almost freely" became "largely pass through" for the Sun's radiation. The new wording is right: greenhouse gases, mainly water vapour, absorb part of the Sun's near-infrared radiation, so "almost freely" was too strong for the whole solar spectrum. The second half (slower escape of the Earth's thermal radiation) is unchanged and correct.
- Assessment: option 1 (`correct`: 0) is still the only true option. Option 2 (the gases stop solar radiation reaching the ground) is still false, because "largely" says most of it passes; options 3 (warmer without the effect) and 4 (ozone thinning) are false.
- Consistency with the solution of j): it says "let visible light pass through almost freely". That is about visible light only, where the claim holds, so it does not contradict the option. tasks.json and solutions.md have no other statement on the greenhouse effect mechanism.
- The solution's effective temperature, recomputed with S = 1361 W/m² and albedo 0.30: -18.6 °C, against "about -18 °C". No number changed, so the other answers were not recomputed in this round.
- Scope: qualitative greenhouse effect, as the FY2 scope note states it. The three languages carry the same change.
- `practice.py check FY2/koe`: OK. Hash d75de9bbe0ea70cc at the start and at the end.
