VERDICT: FAIL

Science review, Lesson 12 · Engineering Lab III: Improve (`jaksot/transatlantic/lessons/lesson-12.json`), 2026-12-10.
Screenshots opened: 29 of 29 (after-390-01..17, after-1280-01..12).

## Major

1. **sol-check, item 2 (assessment, B).** The question gives two mean times and asks "Did the change help?" but never says whether a shorter time is better. The answer "the change probably helped" assumes it is. The page itself has a time where longer is better (Exercise 2, battery life, and the cup that stays warm in `choose`), so the keyed answer holds only under a condition the question leaves out. Fix: name the quantity in the question, for example "the time for the rover to go down the ramp", or "a shorter time is better".
2. **rule (B, honesty of the rule of thumb).** "If it is smaller than the ranges, as in panel B, the readings of the two versions overlap" is stated as a consequence, but it does not follow. Counterexample with five readings each: before 10.0, 10.0, 10.0, 10.0, 11.0 s (mean 10.2 s, range 1.0 s) and after 9.0, 9.9, 9.9, 9.9, 9.9 s (mean 9.72 s, range 0.9 s). The change of 0.48 s is smaller than both ranges, yet no readings overlap. The converse also fails: a change larger than both ranges does not guarantee that the readings stay apart (check question 2: the before minimum can be as low as 19.62 s and the after maximum as high as 19.7 s). The decision itself ("probably helped" / "you cannot say") is a fair and conservative rule for n = 5, about 3.7 standard errors. Only the overlap clause claims too much. Fix: "…, as in panel B, the readings usually overlap and you cannot say."

## Minor

- **rule.** The rule does not cover a change that lies between the two ranges, so it gives no verdict for that case. Adding one line such as "smaller than either range: you cannot say" closes the gap.
- **rule.** "Lesson 9 gives you more tools" uses the present tense for a lesson that comes before Lesson 12. Lesson 9 is also not in the navigation. Check the reference.
- **sol-ex5.** $\Delta\vartheta_1=12.6\,\text{K}$ uses Δ for a fall, so it is positive. The lesson's own definition (change-f, "after minus before") would make it −12.6 K. Fix: call the quantity "the fall" in words, or use a plain symbol.
- **sol-ex6.** "The page does not state NASA's reasons" is only partly true. The NASA page says that the ASPIRE tests were run "to help decide which parachute design to use" and that "two different parachutes were evaluated". It is still true that the page gives no reason for flying the old design first.
- **nasa.** "NASA's managers decided": the page says "Mars 2020 mission management and members of its Entry, Descent, and Landing team … determined". This is close enough, but "the mission team decided" would be more exact. "Sounding rocket" is not in the packet's source summary. I checked it on the NASA page ("Black Brant IX sounding rocket"), and it is correct.
- **sol-check 2.** $\Delta x$ is first given inline and then repeated in the display block. This is harmless.

## Checked (all correct)

- **Figure 2 data.** The SVG coordinates (x = 60 + 180·(t − 12.5) px) give these readings.
  - Panel A, before: 14.6, 14.8, 15.0, 15.2, 15.4 s (mean 15.0 s, range 0.8 s).
  - Panel A, after: 12.7, 12.9, 13.0, 13.1, 13.3 s (mean 13.0 s, range 0.6 s). Change −2.0 s.
  - Panel B, after: 14.3, 14.5, 14.7, 14.9, 15.1 s (mean 14.7 s, range 0.8 s). Change −0.3 s.
  - The dashed mean lines sit at 15.0, 13.0 and 14.7 s.
  - The alt text, caption and in-figure labels agree with these values. The text's −13 % (−13.3 %) is right.
- **Exercise 1.** Sums 48.4 s and 44.0 s, means 9.68 s and 8.80 s, change −0.88 s ≈ −0.9 s, ranges 0.5 s and 0.4 s. The non-overlap check is right, and so is the vocabulary example "−0.9 s".
- **Exercise 2.** 25 h and 40 h, Δt = 15 h, 60 %. The assumption that the battery gives the same charge at both currents is stated, as is the real-battery caveat. The unit reasoning mAh/mA = h is right.
- **Exercise 5.** Sums 63.0 K and 60.9 K, means 12.6 K and 12.18 K, change −0.42 K ≈ −0.4 K, ranges 1.1 K and 1.1 K. The overlap claim (12.7 K > 12.0 K) is right. An unpaired t-test gives about 1.6, so "cannot show it" is honest.
- **Exercises 3, 4 and 6.** The reasoning is sound. In 6(c), "cannot tell materials from stitching" is right.
- **NASA claims.** Against both the packet summary and the live page: the near-exact copy of the 2012 MSL parachute, similar dimensions with stronger materials and stitching, October 2018 (3 Oct), and one parachute ("we only have one parachute and it has to work").
- **Units and rounding.** Rounding to the readings' one decimal is justified. The safety values (5 V, no mains) are sensible. The timings add up: 5 + 60 + 10 = 75 min, the work blocks 10 + 5 + 20 + 15 + 10 = 60 min, and the wrap-up 5 + 2 + 3 = 10 min.
