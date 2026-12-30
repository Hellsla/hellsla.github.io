# Pedagogy review: TSC lesson 1, longer timeline (delta)

Reviewed: `git diff origin/main -- assets jaksot` (working tree, with an uncommitted edit of `lesson-01.json`), shots/ at 390 and 1280 px.

## Blocking
1. The simulation and the table give two different sets of "three eras". The simulation bar says "Racing to the Moon" (1957-1975), "Shuttles, stations and probes" (1976-2011), "Robots, companies and the Moon again" (2012-2026). The table and key concept say "People on the Moon" (1969-1972), "Stations and telescopes" (1990 to today), "The Moon and Mars again" (2021 and 2022). The first objective asks the student to describe three eras, so a second-language learner cannot tell which set is meant.
   Proposal (smallest): remove the era label from the bar, keeping year and count (`sim.js` `.tl-era`, `model.js` `ERAS`; update any test that reads it).
   NOW: "1957 / Racing to the Moon / 25 events". NEW: "1957 / 25 events".
   Renaming the labels to the table's names does not work as it stands: 1957-1968 is not "People on the Moon".

## Polish
2. Checking the guess with the bar is hard: it has only the labels 1957 and 2026, no decade marks, and the ticks of the 2020s run together at 390 px. The list's years settle it (2020s: 7, 2010s: 4). The paragraph is teacher-approved, so as a proposal:
   NOW: "Then check your guess with the bar at the top of the timeline."
   NEW: "Then check your guess with the years in the list."

## Checked
- Time: feasible in 8 min if students explore selectively, which the task allows. The 25 card texts are about 675 words; reading all of them, the intro and the table would take longer than 8 min. Choosing one event in 5 min works: each row has a one-line summary and there are theme filters. Play (about 40 s) is an overview, and Pause is there for reading.
- Dates in the table agree with the cards. Counts and the year range in the text agree with the data (25 events, 1957-2026). The light-day calculation is right.
- The captures still show the older row label "Years on the timeline"; the working tree says "Years" and the note no longer says the timeline stops in 2022 (already with the teacher).

FAIL

## Round 2
Checked `git diff HEAD~1 -- assets jaksot` and the new captures.
1. Resolved: the bar shows only the year and the count, so the table's three eras are the only set.
2. Resolved: the guess is checked with the years in the list.

The third era's "2021 to 2026" and new "Who or what travelled" text agree with the timeline and the note.

PASS
