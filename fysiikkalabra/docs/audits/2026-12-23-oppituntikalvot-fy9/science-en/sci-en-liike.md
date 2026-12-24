# Science review: content/en/units/fy9-liike/kalvot.json (English)

VERDICT: FAIL (2 small text fixes; everything else passes)

## Recomputed
| quantity | own value | slide |
|---|---|---|
| v = 0.60*25 | 15 m/s | 15 m/s |
| A1 = 0.5*15*25 | 187.5 m | 188 m (3 s.f.) |
| A2 = 15*50 | 750 m | 750 m |
| s | 937.5 m | 940 m (2 s.f.) |
| mean speed s/75 s | 12.5 m/s | "about 13 m/s" (< 15 m/s) |
| racers at t1: area A : area B | 2 : 1 | "twice as large" |
| cyclists' slopes | -0.743 and -0.743 | "equally steep" |

Figures agree with the text (bus 25/75 s and 15 m/s; braking directions; throw; cyclists). Units and decimal points are correct.
Simulation fy4-2 has the initial velocity and acceleration sliders, both of which can be negative, a (t, v) graph and
velocity and acceleration arrows: title and notes match.

## Findings
1. MEDIUM (B) | slide `tunnista` | content/en/units/fy9-liike/kalvot_figures.json, key "nopeus pysyy samana"
   - current: `speed stays the same`
   - replace: `velocity stays the same`
   - why: x = x0 + vt needs constant velocity. Constant speed also covers circular motion. The deck and the unit say velocity.
2. MEDIUM (meaning changed) | slide `virhe-laki`, third paragraph | content/en/units/fy9-liike/kalvot.json
   - current: `In a throw straight up the velocity is momentarily zero at the top, but it keeps changing all the time.`
   - replace: `At the highest point only the vertical component of the velocity, $v_y$, is zero. The horizontal velocity stays the same.`
   - why: true, but not what the Finnish says. It describes a vertical throw, while the question and figure (v_y = 0, horizontal v) show an oblique one.
