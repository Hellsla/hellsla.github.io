VERDICT: PASS

Science review, round 2, of Lesson 12 · Engineering Lab III: Improve (`jaksot/transatlantic/lessons/lesson-12.json` at commit 670e2e0f), 2026-12-10. I judged the round-1 fix diff (ff844499..670e2e0f) and what it touches. The packet is stale for the text, so I checked the JSON and the screenshots instead.
Screenshots opened: 29 of 29 (after-390-01..17, after-1280-01..12). They show the fixed text.

## Round-1 items

- **Major 1 (sol-check, item 2): fixed.** The question now says "A shorter time is better." The keyed answer is right: Δx = −0.8 s, which is larger than both ranges (0.6 s and 0.5 s), so the change probably helped.
- **Major 2 (rule): fixed.** The rule now says "If it is smaller than either range, … the readings of the two versions usually overlap and you cannot say." The overlap clause no longer claims too much. The two branches ("larger than both" and "smaller than either") now cover every case, so the Minor about the gap between the ranges is also closed.
- **Ex5 symbols: fixed.** The mean falls are now $d_1$ and $d_2$, "written as positive numbers". "change = 12.18 K − 12.6 K ≈ −0.4 K" is after minus before, which agrees with change-f.
- **Ex6 wording: fixed.** The solution now says that the tests were run to help decide which parachute design to use, but gives no reason for flying the old design first. This matches the NASA page.
- **NASA wording: fixed.** It now says "the Mars 2020 mission team decided". The block is now a closed box whose title names Exercise 6, and its content is unchanged.
- **Ex3 (side change): correct.** The new "A different ramp angle" is more exact than "steeper", because the exercise does not give the direction of the change.

## Still open (Polish, not blocking)

- "Use what you learned in Lesson 9" points to a lesson that is still not in the navigation, which shows Lessons 1–8 and 12. Check that Lesson 9 exists and covers spread.
- In the Ex6 solution, "The page says…" could be read as this lesson page. "The NASA page says…" would be clearer.

## Nothing new is wrong

I checked these things in the changed blocks:

- **Step 2 frame** ("[quantity]", "[value with unit]"): fine.
- **Step 3** ("about five of your twenty minutes"): consistent with the work blocks.
- **Step 4** (at least five tries, the same number as for version 1 or more): consistent with "same number of tries" in Key concepts and the rubric. A larger n only makes the comparison stronger.
- **Weakness-list example row** ("Tries 2 and 4: the lid fell off", high, yes): sound.
- **Moved before-and-after table**: its content is unchanged.

I reran the numbers in a script: 9.68 s and 8.80 s with Δ = −0.88 s; 25 h and 40 h, a change of 60 %; 12.6 K and 12.18 K with Δ = −0.42 K; −0.8 s; −13.3 %. All of them agree with the page. The round-1 figure data check still holds, because Figure 2 has not changed.
