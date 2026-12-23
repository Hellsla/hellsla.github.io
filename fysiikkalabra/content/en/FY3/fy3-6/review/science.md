VERDICT: PASS
CONTENT-HASH: 46a063cd45e1eb5e

## Blocking

## Polish
- lesson.md:43–44 — the calorimeter figure labels the water $T_\text{v}$, $m_\text{v}$, but the worked example and the simulation write $T_\text{w}$, $m_\text{w}$ — use the subscript w in the English figure.
- lesson.md:45 — the "after" panel shows a heat arrow $Q$ beside "same $T$ everywhere"; at equilibrium no net heat is transferred — say in a caption that $Q$ was transferred before equilibrium was reached.
- lesson.md:14 — "sand … gets many times hotter with the same energy" can read as a ratio of temperatures and omits equal masses — "the temperature of an equal mass of sand rises about five times as much".

## Checked
- Definitions: heat as energy in transfer, $c$, $C = cm$, thermal equilibrium and calorimeter are right; "phase does not change" is stated at the formula, in the summary and in the worked example.
- Model: the balance equation, its signs, the derived weighted mean and the no-loss assumption are correct and stated where used.
- Recomputed in one script, all match: worked example 5656.5 J, 374.6 J/(kg·K) (24.6 °C gives 383), 35 °C mixture, find-the-error 6.6 °C (also in kelvins) and 30.0 °C, bathtub 29.09 kg (mistakes 220, 21.3), check 3 890.6 (mistakes 768, 501), exit ticket 419 kJ and ×9.3.
- Predictions, checks and find-the-error: exactly one correct option each; every distractor is wrong and its feedback gives the right physics and numbers.
- Significant figures: each answer is limited by the temperature difference the text names; accepted tolerances contain the rounded answers.
- Simulation run in the English preview: 26.8, 44.0, 40.0, 55.0, 63.1 and 24.6 °C, with $Q$ given out equal to $Q$ received; a cold object (5 °C in 50 °C water) gives the right negative sign.
- Changed code: Immerse now starts from a click event; Enter on the button starts the run, both temperatures approach and end at 24.618 °C. The assertion change replaces mousedown with click only; expected values and tolerances are the same.
- Experiments: each locks everything but the varied parameter, and `simState` gives Teq and CB at those values.
- Figures: measured in the images, the $\Delta T$ brackets are about 1 : 5.1 (theory 5.2) and the bars fit the axis; the calorimeter's numbers match the worked example.
- Scope: inside FY3; the exponential approach is stated to be illustration only.
