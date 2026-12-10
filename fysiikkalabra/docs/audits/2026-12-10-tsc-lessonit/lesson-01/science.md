VERDICT: PASS

Second-round science review of TSC Lesson 1 (`jaksot/transatlantic/lessons/lesson-01.json`, sha256 95b026cb…, commit e66a0a86; figure `kuvat/space-timeline.svg`), 2026-12-10. I judged the whole file again, not only the round-1 points.

## Blocking

None. Both round-1 blockers are fixed:
- **`eras`, "A number to remember", column 1, and the `eras` note:** these now say "Seven Apollo missions set out to land … Six landed", and the note names Apollo 13. That is correct: Apollo 11–17 are the seven, and 13 did not land. The `sources` lead no longer leans on NASA's wrong "seven landed" sentence.
- **`sol-ex1`, the check:** it now reads 90 min = 1.5 h, and 24 h / 1.5 h = 16. That is correct.

## Polish

- **`eras`, "Who or what travelled", column 2:** "a crew without a break since November 2000, usually of seven people" can be read as covering the whole period. Crews were 2–3 people until 2009, then 6, and 7 only in recent years. Suggested wording: "today usually seven people".
- **`vocabulary`, "orbit":** "around a planet or a moon" leaves out orbits around a star (Earth around the Sun). Suggested wording: "around a planet, a moon or a star".
- **`sol-ex5`:** In the rewrite of A, "the thing that changes" is the year. That is an observed trend, not a quantity the team changes. Ten winters also mostly show variation from year to year. The solution does not claim it answers "climate change", so this is acceptable at this level (C). One clause such as "a trend, not a cause" would make it sharper.
- **`sol-ex2`, the check:** "a few kilometres in every second" for 8 km/s is loose. "About eight kilometres" would be exact. This is cosmetic.

## Checked

- **Dates in the timeline, the `eras` table, the SVG and the alt text** all agree:
  - Apollo 11 landed 20 Jul 1969.
  - Apollo 17 launched Dec 1972 and was the last landing.
  - Hubble launched 24 Apr 1990.
  - Zarya launched 1998, and the station has had a crew without a break since Nov 2000.
  - Ingenuity first flew 19 Apr 2021.
  - Artemis I flew 16 Nov to 11 Dec 2022.
  - The SVG dots are spaced equally (66 px apart), as `timeline-intro` and the caption say.
- **Artemis I duration:** I recomputed it from the launch (06:47:44 UTC) and splashdown (17:40:30 UTC) times: 25 d 10 h 52 min 46 s, so 25 d 10 h 53 min. Correct.
- **Meteosat-1 (1977), the ISS period of about 90 min and its speed of 5 mi/s** are consistent with the cited pages and with known values.
- **Exercises, recomputed with my own script:**
  - ex1: 1440/90 = 16. Giving two significant figures is justified.
  - ex2: 5 × 1.609 = 8.045, so 8 km/s with one significant figure. The car value of 0.03 km/s (108 km/h) is plausible.
  - ex3: 610.88 h, so 611 h. The check is valid: 25.45 d > 25.42 d.
  - ex4: 21 days (30 − 16 + 7). 50 − 21/365 = 49.94, so 49.9 a. A count with leap years gives 49.94 too.
- **`sol-ex6`:** The round-1 polish has been applied: there is a criterion for "right", comparison (2) is named as the fair test, and (1) is said to be weaker because of the named confounder. The reasoning is sound.
- **`sol-ex5`:** B is the only testable question, and the reasons for rejecting A and C are right. The untestable rewrite of C has been removed.
- **Exit ticket answers 1–3:** correct and consistent with `course` and `vocabulary`.
- **`challenge-criteria` and `concepts`:** they agree with the solutions. They contain no physics claims beyond the level.
