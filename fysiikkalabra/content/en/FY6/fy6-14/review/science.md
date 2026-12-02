VERDICT: PASS
CONTENT-HASH: eca5b9ada88f4440

## Blocking
- none

## Polish
- none

## Checked
- delta: inquiry.json koe-4 is no longer `optional`; it becomes a core experiment. The physics does not change, and the conclusion (`after`: koe-1..3) does not depend on it.
- koe-4 setup: U = 5.0 V, R = 330 Ω and forward direction are locked, and only the component varies, so the threshold-voltage comparison is isolated. simState gives the measured keys UD and I (mA).
- Recomputed with my own bisection of the sim's diode model: silicon 0.71 V / 13.0 mA, red LED 1.90 V / 9.4 mA, blue LED 2.87 V / 6.4 mA. Both LEDs stay under IMAX 20 mA, the thresholds come in the order the theory gives, and they agree with the glossary ranges (Si about 0.6–0.7 V, LEDs 1.8–3.3 V).
- The teacher-approved figure pictures (hero, suunnat) and the lesson.md figure changes are carried under teacher-figure and are not judged here.
