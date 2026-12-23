VERDICT: PASS

Pedagogy and teacher-usability review of the closed box `for-teachers` on transatlantic-mission-projects.html (TSC 98.4). This does not approve the text or the look; the teacher decides those.

## Blocking
None.

## Polish
Teacher's planning (items stated on the project pages or in the draft guide, missing from "You need"):
1. B1: add "a stairwell or a hill, and a teacher or an adult with each group" (the page's own words). This is the most important item, because it affects staffing.
2. C1: obstacles, tape, tape measure, timer. C3: the controller board and a timer. A1: warm water and paper towels. A2: battery or USB power. D2: testers (the page asks for at least 10 if possible).
3. A2 takes a school day in the paper-log version and does not fit in one lesson. One clause would help the teacher plan it.

Clarity:
4. "You" is the teacher in the introduction and column head, but the student team in "not your own measurement" (B1) and "your own data" (D1). Use "the team's own".
5. B3: "Frames of card, straws or sticks" is a fallback for something the box never names. Start it with "If nothing can be printed:".
6. A2: the fallback drops the light reading and the automatic rule. Say so, as A3, C1 and C3 do: "logs temperature only; no light reading, no rule".
7. B2: the draft guide marks "a Raspberry Pi 5 will do" as not checked against the data portal. Drop the example.

Layout:
8. The closed summary sits very close to "Related pages", especially at 390 px, so that heading can look like the box's content. Add space below.

## Checked
- All four captures (closed and open, 390 and 1280 px) and the box text in jakso.json, compared with all twelve project pages and the draft guide in README.md.
- No contradiction with a project page. The drone statement agrees with C2. There are no prices, counts, inventory, robot model names, promises or new safety instructions.
- Student confusion: low. The box is closed, last before "Related pages" and titled "For teachers". It gives away no prediction or result.
- Phone: the table stacks by project with repeated labels, with no visible clipping. It is long but easy to scan. Desktop: three columns, legible.
- Fallbacks that narrow the conclusion say so for A3, C1 and C3, and the introduction states the principle.
- Not checked: live interaction and screen-reader behaviour.

## Teacher guide

FAIL

Review of the draft guide README.md (can a teacher run the 12 projects with it?), checked against the box text, the twelve project pages with their beginner versions, and Lessons 7 to 9. The verdict at the top of this file concerns the box only.

### Blocking
1. **Teacher-made material is not named.** The D1 beginner version and Lesson 7 MVP start from a data set with marked faults that the teacher gives; the B2 beginner version and MVP start from data the teacher gives. The guide lists "a data set" under "You need" (D1) and offers a downloaded set only as a fallback (B2). Add a "Prepare before Lesson 7" line: D1, a few hundred readings with at least 10 marked faults; B2, one quantity, a short period, image pair, source and date.
2. **Teacher decisions that B3 cannot start without are missing.** The project page says "Your teacher sets" the size limit, and refers to the largest load the teacher allows. The guide mentions neither.

### Polish
- "Which version it builds" is never explained. Say: each project page has a beginner version and an advanced extension, and Lesson 7 gives an MVP. Say who chooses.
- B1: the guide and the project page use one sensor, but the Lesson 7 MVP table says "Two sensors read at two heights". Tell the teacher which applies; the pages need the same fix.
- B3: the project page offers straws, sticks and card as normal materials, not only as a fallback when nothing can be printed.
- "The program template": no template is named. Point to the Lesson 5 program examples.
- A2: there are two runs (without and with the rule), each a whole day if possible, or two boxes side by side. Lesson 9 needs the data, so say when they are run.
- "You need" omits room and consumable items: A1 warm water (at most 50 °C, as on the page) and paper towels; A2 a daylight place, a timer, battery or USB power for the fan; A3 a room that can be darkened, a ruler, a source for sunlight on Mars.

### Checked
- One row for each of the twelve projects; tools and fallbacks broadly match the project pages.
- Narrowed conclusions are stated for A2, A3, B1, C1 and C3.
- Lesson numbers and the 75 min length match Lessons 7 to 9.
- Drone statement, open questions in place of new safety instructions, and no counts, prices, inventory or robot model names: in order.
- Not checked: the [check] sensor claims (science review) and build times.

## Teacher guide, Delta 2

FAIL

Delta review of the changes to README.md against the two Blocking items and the Polish list above.

### Blocking
1. **B2 image pair is still missing (rest of Blocking 1).** The B2 beginner version ("Describe one pair of images and one graph ... with data your teacher gives you") and the Lesson 7 MVP both need an image pair from the teacher. "Prepare before Lesson 7" asks only for a data set, and only for "a team that needs it", so a teacher following the guide would have no images for the team. Suggested line: "**B2:** for each team that builds the beginner version or the MVP, give an image pair and a data set: one quantity, a short period, with the source and date."

### Polish
- B1: the guide still does not say whether the Lesson 7 MVP's two sensors or the project page's one sensor applies.
- "The beginner version or also the advanced extension": the Lesson 7 MVP, a third level, is still not mentioned here.
- D1: "teams that do not make their own": the Lesson 7 MVP gives every D1 team the teacher's data set.

### Resolved
- B3: size limit and largest load are now listed. D1: the marked data set is listed.
- Which version is built, the program examples, B3 card, straws and sticks, A2's two runs and Lesson 9, and the A1, A2 and A3 room items and consumables are fixed.

## Teacher guide, Delta 3

PASS

Delta review of the one Blocking item of Delta 2 in README.md.

### Blocking
None. The B2 image pair is fixed: "Prepare before Lesson 7" now asks the teacher to give each team that builds the beginner version or the Lesson 7 MVP an image pair and a data set (one quantity, a short period, source and date). Nothing new blocks.

### Polish
- Still open from Delta 2: the guide does not say whether B1 uses the Lesson 7 MVP's two sensors or the project page's one sensor.

### Resolved
- The Lesson 7 MVP is now named as a build option, and D1 states that every MVP team uses the teacher's data set.
