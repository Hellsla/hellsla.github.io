# TSC Mission Projects: running them in Ahjo Makerspace

Draft guide for the teacher (work queue 98.4). Not published on any page and not approved.
Marks: **[check]** = not verified on the maker's own page or on the device; **Open** = the teacher decides.

## For every project

- Each project page gives the research question, the steps, a safety box and the full list under “What you need”. This guide sums up the main equipment, gives a fallback and adds notes for the teacher.
- Before Lesson 7, agree with each team what it builds: the Lesson 7 MVP, the beginner version or also the advanced extension on its project page. Try the set-up and the program yourself first (the program examples are in Lesson 5).
- No drone is flown in any project. Drone-style questions are studied in simulation only.
- A fallback that changes what is measured also changes what the team may conclude. Ask the team to say so in its report.

## Prepare before Lesson 7

- **A1:** choose the layer materials for each team.
- **B2:** for each team that builds the beginner version or the Lesson 7 MVP, give an image pair and a data set: one quantity, a short period, with the source and date.
- **B3:** set the size limit of the frames and the largest load allowed.
- **D1:** have a data set ready (every team that builds the Lesson 7 MVP uses it): a few hundred readings with at least 10 faults marked.

## Project by project

| Project | How to run it | You need | Fallback |
|---|---|---|---|
| **A1** Keep the habitat warm | Wrapped cups of warm water; read the temperature drop after 10 min. | Identical cups with lids, layer materials, a thermometer for liquids, a measuring jug, a ruler, a timer, a tray | A temperature sensor made for use in liquids |
| **A2** A greenhouse that looks after itself | Log temperature and light in a closed box, first without a rule, then with one. | A clear box, a micro:bit V2 or an Arduino, temperature and light sensors that can sit inside the box, a fan and a driver for it (an LED tests only the program) | A thermometer and a paper log sheet: temperature only, and no rule is tested |
| **A3** Power for a Mars settlement | Tilt a small solar cell under a fixed lamp and work out P = U²/R. | A small solar cell, a small load resistor (a few ohms), a voltmeter or an Arduino, a lamp, a stand with an angle scale | A light-dependent resistor on the stand: it shows only whether the light gets stronger or weaker with angle, not how much, and not the electric power |
| **B1** Send a sensor up the hill | Read air pressure at known heights in a stairwell or on a hill. | An air-pressure sensor that resolves 0.1 hPa or finer, a way to log it, a tape measure, a stairwell or a hill, a teacher or an adult with each team | A phone with a barometer that shows 0.1 hPa or finer, or ready data marked as not the team’s own measurement, which cannot show what the team’s sensor detects |
| **B2** Finland and Florida from space | Compare one quantity from open satellite data for the two places. | A computer with a browser, a network connection, a spreadsheet | A data set downloaded beforehand |
| **B3** The strongest satellite frame | Build frames of one material and load them until they give way. | Frame material, a scale, known masses, a flat loading plate, a tray, a ruler, safety glasses | If nothing can be printed: frames of card, straws or sticks |
| **C1** A rover that dodges obstacles | Count how often the rover avoids an obstacle at different distance thresholds. | A ground robot kit with a controller and a distance sensor, obstacles, tape, a tape measure, a timer | A card rover moved by hand, with a ruler and a written rule table: it tests the rule only |
| **C2** Map a disaster area | Count the steps different search routes need on a grid. | Paper grids and dice, or a computer | Paper only: compare a random route by the cells it misses |
| **C3** Deliver the load | Run a line-following cart with different loads. | A ground robot with two driven wheels and a controller, a line sensor or two light-dependent resistors, dark tape, known loads, a scale, a timer | A cart pushed by hand: it tests the sensors and the rule, not the drive or the effect of the load |
| **D1** Catch the faulty sensor | Set an alarm rule on a data set with marked faults and count catches and false alarms. | A spreadsheet and a data set with the faults marked; a micro:bit V2 or a Raspberry Pi 5 to log the team’s own data is optional | A made-up data set, marked as made up |
| **D2** The screen mission control needs | Time testers' decisions with two screen layouts. | Paper, slides or a web page, a timer, a result sheet with tester numbers only, classmates as testers | Paper only |
| **D3** Rules or AI? | Compare simple allocation rules with a random search. | Paper and dice, a spreadsheet or a short program | Paper only |

## Notes on the tools

- **A1:** the project page also asks for warm water (at most 50 °C) and paper towels.
- **A1:** a bare temperature sensor from an electronics starter kit is not made to be put in water **[check the data sheet]**: see decision 1 below.
- **A2:** a fan usually needs more current than an output pin can give, so it needs a driver or a transistor stage and a suitable supply **[check your fan and board]**. Use a separate temperature sensor inside the box: the board stays outside a hot box, and a micro:bit's built-in reading comes from its processor **[check]**. The project needs two runs, on two days or in two identical boxes on the same day, plus a place with daylight and a timer. The data is needed in Lesson 9.
- **A3:** work out the power from P = U²/R, where U is the voltage across the load resistor. You also need a room that can be darkened, a ruler and a source for the sunlight on Mars. On an Arduino Uno with the default reference one step is about 5 mV, which is coarse for a reading near 0.1 V. A light-dependent resistor's resistance is not proportional to the light.
- **B1:** not every phone has a barometer **[check]**.
- **B3:** card, straws and sticks are also normal materials on the project page.
- **B2:** check that the data portal works on the computer the team uses **[check]**.
- **C1, C3:** do not assume that a chassis or a kit includes a distance sensor or a line sensor **[check your set]**; a controller may need a motor driver **[check]**.

## Time

Lessons are 75 minutes: build in Lesson 7, test in Lesson 8, data in Lesson 9. A2's runs of a whole school day do not fit inside one lesson, so plan who starts and reads them. Build times for the other projects have not been measured **[check]**.

## Teacher's decisions (2026-12-22)

1. **A1:** put into water only a waterproof sensor made for that purpose, or a thermometer for liquids. Keep the other electronics apart from the water.
2. **A3, C1, C3:** the teacher checks the wiring and the voltage before students connect a panel, a sensor or a battery to the controller board.

3. **A2:** the teacher also checks the fan circuit before the power is switched on.

## Open questions for the teacher

1. **C1, C3:** which controller and which sensors go on the robot each team gets?
2. **B3 and A1:** are the safety boxes on the project pages enough for your room, or does the school require something more?

## Unverified claims

The makers' pages could not be opened when this draft was written, so the claims marked **[check]** are unverified.

## Laatikko sivulla

Suljettu laatikko Mission Projects -sivun loppuun (`jaksot/transatlantic/jakso.json`, lohko `for-teachers`). Paikka (B 541) sekä teksti ja ulkoasu (B 553) on hyväksytty; turvallisuuslinjaukset B 555 ja B 560. Sanatarkka teksti: `laatikon-teksti.md`. Kaappaukset: `box-closed-*.png` ja `box-open-*.png` (390 ja 1280 px).
