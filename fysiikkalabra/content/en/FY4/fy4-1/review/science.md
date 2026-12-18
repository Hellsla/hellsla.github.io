VERDICT: PASS
CONTENT-HASH: a2046d1eed3fb05f

## Blocking

## Polish
- lesson.md:338 (Common misconception) — "an object can be ahead and still move more slowly" uses "ahead" without a direction (guardrail "Motion graphs": say "ahead" only for motion in the positive $x$ direction, and say so) — e.g. "an object can be at a larger position and still move more slowly".
- inquiry.json pr-nopeus prompt — "takes 16 min in all" could be read as including the shop stop; the average speed is still s/t either way, but lesson-answers.py says "16 min of riding": the same words in both would remove the doubt.

## Checked
- Definitions of position, displacement (vector, sign = direction), distance (route length, non-negative), velocity, speed $|v|$ and average velocity agree with the glossary; vectors $\overline{v}$, $\Delta\overline{x}$ with components on a line.
- One script recomputed every number: example 2.5 m/s and 170 m (≈ 9 km/h); exp-1 4.0 (mistakes 2.0, 40); exp-3 −3.0 (3.0, 30); robot least-squares slope 1.494 ± 0.029 m/s, intercept 4.10 m, line at 10 s 19.04 m, mistakes 1.91 / 1.3 / 0.67; sled 5.0 m/s, 39 m, x₀ = −11 m, mistakes 50 / 74 / 5.0; check-2 13 m, origin at 4.8 s, mistakes 25 / 37; retrieval 15 / 7.5 / 0.25 km/h; Find-the-error −3.0 m/s; cart E path 16 m, Δx = 0.
- Predictions: exactly one correct option in each; values quoted in the feedback (A 20 m and B 40 m at 10 s; C stays 20 m ahead; A and D meet at 6 s at 12 m) match sim.js CASES.
- Experiments: `tapaus` locked, `t` varied, measured keys `xA` and `x2` are in `simState`; initial values "1"/"2"/"3" match the select options; the suggested moments 4.0, 6.0 and 10 s fall on the 0.5 s slider steps.
- sim.js implements x = x₀ + vt, case 4 piecewise (out 4 s, rest 2 s, back 4 s), path s correct for negative v; the model box states instant full speed, no friction, and the case 4 exception; velocities shown only as arrows, as the text says.
- Figures: the displacement axis is to scale (40 px/m; +6 m, −5 m); the jogger graph has 170 m at 60 s exactly; the robot points and fitted line are placed to scale; the cart E graph is right; the slope schematic is labelled schematic; the option figures show the misconception each option names.
- The worked example solves symbolically first, justifies using x₁ as x₀ (t₁ = 0) and its exactness, and the reasonableness check is independent.
- Robot solution: the reading accuracy and the least-squares uncertainty justify two figures; the slope is taken from the fitted line, not from neighbouring points (guardrail).
- Exit ticket, check-1 distractors and the check-3 model answer agree with the theory.
- Scope: FY4 uniform rectilinear motion and graphs; nothing beyond it.
