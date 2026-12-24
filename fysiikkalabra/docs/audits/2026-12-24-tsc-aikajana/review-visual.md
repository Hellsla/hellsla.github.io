# Visual and editorial delta review: lesson 1 space timeline

## Blocking
- [Major] `model.js`, event `philae` (also `p-lander.svg` alt text): Philae reuses the lander drawing with a **parachute**. A comet has no atmosphere and Philae had no parachute, so a physics student sees an impossible landing. Fix without redrawing the approved set: give Philae a copy of `p-lander.svg` with the parachute paths removed (alt text without "with a parachute above it"), with the teacher's approval; or add to its credit line "The drawing shows a lander with a parachute; Philae used none."

## Polish
- [Minor] James Webb credit line: a space is missing, "not Webb.Facts and date". Fix: end the string `'… not Webb. '`.
- [Minor] Intro, third paragraph: the student checks a decade guess "with the bar", but the bar labels only 1957 and 2026, and near events merge at 390 px (2021). Add decade marks to the bar, or say "with the timeline".
- [Minor] `p-capsule.svg` shows the Moon, also for Vostok 1 and Demo-2, which stayed in Earth orbit. For the teacher to decide.

Already with the teacher, not repeated: the eras note "The timeline stops in 2022" and the row label "Years on the timeline".

## Checked
- Captures: start, moon, open, playing, eras, intro, each at 390 and 1280 px.
- Built page: opened cards (Sputnik, Vostok, Spirit/Opportunity, Pathfinder, Voyager, Webb, light-day) at 390 px; the bar at 390 px.
- Measured at 360, 390 (reduced motion) and 1280 px with 11 cards open: no horizontal overflow, no page errors; Play hidden under reduced motion.
- Not covered: keyboard and screen reader behaviour was read in the source only; no content hash (no packet for this unit page).

FAIL

## Round 2 (diff HEAD~1)
- Major fixed: Philae has its own lander drawing without a parachute, and its alt text matches.
- Fixed: the Webb credit space; the guess sentence now points to the years in the list.
- Bar without the era name lays out cleanly; the two table texts read well.
- Still with the teacher: the Moon in the capsule drawing. No new findings.
- Checked: Philae and Webb cards and the bar at 390 and 1280 px; shots eras (390, 1280), intro-390, start-1280. No horizontal overflow.

PASS
