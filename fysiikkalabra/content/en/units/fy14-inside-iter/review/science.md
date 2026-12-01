VERDICT: PASS
CONTENT-HASH: 8c261bd04112f214

## Blocking

None.

## Polish

- Key idea: the energy confinement time is "how long the plasma keeps its energy once the heating is off". This is acceptable at this level (C). "Stored energy divided by loss power" would be more exact.
- Key idea: the loss channels are still named twice, in the first and second sentences. This is not an error.
- "Gain is not electricity": the 170 MW counts only the 500 MW of fusion heat. In a real plant the 50 MW of heating also ends up on the walls, and the blanket adds heat of its own. This is a stated, level-appropriate simplification (C) and does not change the conclusion.

## Checked

The hash was 8c261bd04112f214 at both start and end. I recomputed everything in one script.
- **Round-1 item 1, fixed.** The Key idea now says that $Q > 1$ needs a plasma that is hot, dense and confined long enough. It gives "helium alone replaces all the leaking heat → outside heating off" as the ignition condition. This agrees with check-1 ("ignition, Q grows without limit") and with teacher.md's difficulty bullet. "A larger plasma loses heat more slowly, which is why ITER is so big" puts the cause in the right direction.
- **Round-1 item 2, fixed.** The teacher.md Assessment bullet now matches check-explain: 2000 MW, about 670 MW, 250 MW, about 420 MW before the plant's own use, plus one more requirement. My figures are 2000, 666.7, 250 and 416.7 MW.
- **Worked example:** Q = 10 and P_α = 99.4 MW. The figure 99.4/(99.4+50) = 0.665 supports "two thirds". Helium heats the plasma about twice as much as the external heating, so "burning plasma" holds. The momentum argument gives an alpha share of 3.54 MeV.
- **gain-alpha:** Q = 3.0 and P_α = 47.73 MW. A student's rounded 48 is inside the 3 % tolerance. The mistake values are right: 15.9 is the share taken of the heating and 192 is the neutron share. 47.7/80 = 60 %.
- **tritium:** N = 7.093·10²² and m = 0.3553 g. The mistake values are right: 0.000888 g, 0.237 g (deuterium) and 355. The fast-pairs figure of 2814 pulses per kg is right.
- **Nuclear data from NIST masses:** D–T releases 17.59 MeV and ⁶Li + n releases 4.78 MeV.
- **Other figures:** JET's 16/24 = 0.67. 500/3 ≈ 170 MW. The plasma is about 2.5·10⁵ times less dense than air. 150 million °C is about ten times the Sun's core temperature. 4 K is below −269 °C.
- **Bar chart:** it is to scale at 0.5075 px/MW. The bars give 50.2, 500.5, 99.5, 110.3 and 620.7 MW.
- **Choices:** review, pred-heat, pred-gain, find-error and check-1 to check-3 each have exactly one correct option. Every distractor is wrong, and its feedback is physically right.
- **Model answers and criteria:** the explain answers and criteria (explorer, pair-gain, check-explain) match their prompts. The statement that no magnetic-confinement D–T experiment has reached Q = 1 is correct.
