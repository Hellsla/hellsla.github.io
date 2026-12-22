VERDICT: PASS
Source: jaksot/transatlantic/lessons/lesson-04.json (science, maths and factual review, round 2, 2026-12-10)

## Blocking
None.

## Polish
- Exercise 6 task: "must reach the escape speed" does not say what for ("to leave the world for good"). The solution's principle says it. Reaching the Moon in Verne's story needs a little less than Earth's escape speed, so this is a simplification at the right level (C). Optional: "... must reach the escape speed to leave the world, ...".
- Book Club table: "The speed needed to leave a planet" also covers the Moon. "a world" would match Exercise 6.

## Round 1 findings and their fate
1. **Ahjo/Garage table (A): fixed.** Every cell now comes from jakso.json. Garage row 1 is "the class is a workshop … the teacher guides by asking questions" (line 123). Garage row 2 is "invent, build, test and present" (line 123). Ahjo row 1 is "a makerspace where physics meets building, measuring and testing" (line 124). Ahjo row 2 is the Ahjo sentence on line 75. "Pluris Academy … in Orlando" is on line 432. The "What guides the work" row is gone. The note's source claim is now true.
2. **Exercise 6(b) cause (A): fixed.** The tabulated g is below GM/R² (Earth 9.82, Moon 1.624, Mars 3.728), and NASA uses GM and the mean radius. I recomputed from NASA's GM: 11.186, 2.376 and 5.027 km/s. All three computed speeds are low (11.18, 2.372 and 5.015), as the text says. "Within about 0.5 %" holds (0.05, 0.32 and 0.29 %). "Exact for a round, non-rotating world" is correct.
3. **"before real rockets" (A): fixed.** It now reads "before real spaceflight".
4. **Six-hour weeks and winter gap (B): fixed.** Spring is 2–3 weeks (2026: 21 days; 2027–2029: 14 days) and autumn is always 7 days, so "one to three weeks twice a year" is correct. The winter offsets UTC+2/UTC−5 and the 7 h gap are now stated.
5. **Florida time zone (B): fixed.** The text now says "Orlando, Florida on UTC−4" and adds that the west of Florida is in another time zone. Exercise 1 gives UTC−4 as data, which is acceptable.
6. **Exercise 6 condition (B): fixed.** The task now reads "gets all its speed at the start, with no engine after it", and the solution's rocket/gun check still agrees with it.

No new errors came in with the changes.

## Checked
- Time: (+3)−(−4) = 7 h; 15:30 → 08:30; 12:00 → 19:00; exit 16:00 → 09:00. The card example and Figure 2 (15:00/08:00) agree with the stated gap.
- Exercise 6 recomputed in Python. 2gR = 1.250·10⁸, 5.628·10⁶ and 2.515·10⁷ m²/s². v = 11.2, 2.37 and 5.02 km/s to three significant figures. Earth/Moon = 4.7, matching "four to five times". The energy derivation and the cancelling of m are correct.
- Minutes: input 6+5+4 = 15, work 4+8+4+10+4+15 = 45, wrap-up 10 + check 5 = 15, total 75. The challenge (10 min) and the exercises (15 min) are labelled as after-lesson work.
- Exercises 1–5 and the check answers are correct and have complete model solutions. The warm-water safety rule is kept.
