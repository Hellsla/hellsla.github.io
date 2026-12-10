VERDICT: PASS
CONTENT-HASH: ad8ce9f8b98855f1
SCOPE: delta added-exercise from 4ddc19b2fcb1d05d base 16be6589b711

## Blocking

## Polish

## Checked
- Hash ad8ce9f8b98855f1 at the start and the end. I judged only L1-11.
- Physics: $v = f\lambda$, so $\lambda = v/f$, solved symbolically before the numbers. The kHz→Hz conversion is shown. The speed of sound 343,4 m/s at 20 °C is given in the task and is MAFY's value. The colder-air remark (331 m/s at 0 °C) is right.
- Recomputed in one script:
  - $\lambda = 0{,}1717\,\text{m}$ (decade $10^{-1}$)
  - at 331 m/s: 0,166 m, the same decade
  - 20 kHz gives a tenth of this, as the reasonableness check says
- Distractors recomputed:
  - $T = 5\cdot10^{-4}\,\text{s}$ ($10^{-3}$, period taken as wavelength)
  - $f = 2\cdot10^4$: 0,0172 m ($10^{-2}$)
  - $f = 2\,\text{Hz}$: 172 m ($10^{2}$)
  - Each feedback names its error correctly.
- Exactly one option is correct.
- Scope: the wave equation is a prerequisite from the chapter on wave propagation, and it fits level 1.
- answers.py uses the task's 343,4 m/s rather than the file's default V = 340. This is right for this task, and the asserts match the reference and the extremes.
