# TSC Mission Projects: running them in Ahjo Makerspace

Draft guide for the teacher (work queue 98.4). Not published on any page and not approved.
Marks: **[check]** = not verified on the maker's own page or on the device; **Open** = the teacher decides.

## For every project

- The student page of each project gives the research question, the steps and a safety box. This guide adds only the tools and a fallback.
- Tell each group before Lesson 7 which version it builds. Try the tools and the program template yourself first.
- No drone is flown in any project. Drone-style questions are studied in simulation only.
- A fallback that changes what is measured also changes what the group may conclude. Ask them to say so in their report.

## Project by project

| Project | How to run it | You need | Fallback |
|---|---|---|---|
| **A1** Keep the habitat warm | Wrapped cups of warm water; read the temperature drop after 10 min. | Identical cups with lids, layer materials, a jug, a timer, a tray, a thermometer for liquids. | The temperature sensor in the Arduino Starter Kit (TMP36 **[check]**) with an Arduino. A bare component of this kind is not made to be put in water **[check the data sheet]**: see Open 1. |
| **A2** A greenhouse that looks after itself | Log temperature and light in a closed box, first without a rule, then with one. | A clear box, a micro:bit V2 or an Arduino with a temperature and a light sensor, a fan or an LED, battery or USB power. The micro:bit's built-in temperature reading comes from its processor, so treat it as approximate **[check]**. | One thermometer and a paper log sheet every 30 min (the beginner version on the page). |
| **A3** Power for a Mars settlement | Tilt a small solar cell under a fixed lamp and work out P = U²/R. | A small solar cell, a small load resistor, a voltmeter or an Arduino analogue input, a lamp, an angle stand. On an Arduino Uno with the default reference one step is about 5 mV, which is coarse for a reading near 0.1 V. | Put a light-dependent resistor (LDR) on the tilting stand and record the reading against the angle. This shows how the light on a surface changes with angle. It does not measure electric power, and an LDR's resistance is not proportional to the light. |
| **B1** Send a sensor up the hill | Read air pressure at known heights in a stairwell or on a hill. | An air-pressure sensor that resolves 0.1 hPa or finer, something to log it, a tape measure. | A phone with a barometer (not every phone has one **[check]**), or a ready data set of pressure against height, marked as not the group's own measurement. |
| **B2** Finland and Florida from space | Compare one quantity from open satellite data for the two places. | A computer (a Raspberry Pi 5 will do **[check that the data portal works on it]**), a network connection, a spreadsheet. | A data set you download beforehand. |
| **B3** The strongest satellite frame | Build frames of one material and load them until they give way. | Frame material, a scale, known masses, a flat plate, a tray, a ruler, safety glasses. | A frame of card, straws or sticks if nothing can be printed. |
| **C1** A rover that dodges obstacles | Count how often the rover avoids an obstacle at different distance thresholds. | A ground robot with motors (a JIT-ROBOT03 chassis or a VEX V5 robot), its controller (an Arduino or a micro:bit for the chassis **[check which fits]**), a motor driver where the controller needs one, and a **distance sensor**. Do not assume that a chassis or a starter kit includes the sensor **[check your set]**. | A card rover moved by hand, with the distance read from a ruler and the decision taken from a written rule table. It tests the rule, not the sensor or the braking. |
| **C2** Map a disaster area | Count the steps different search routes need on a grid. | Paper grids and dice, or a spreadsheet or a short program on any computer. | No fallback needed. |
| **C3** Deliver the load | Run a line-following cart with different loads. | A ground robot with two driven wheels and its controller, **a line sensor or two LDRs** facing down, dark tape, known loads, a scale, a timer. Do not assume that a robot set includes a line sensor **[check your set]**. | A cart pushed along the route by hand, with the steering decisions read from the two sensors on a screen. It tests the sensors and the rule, not the drive. |
| **D1** Catch the faulty sensor | Set an alarm rule on a data set with marked faults and count catches and false alarms. | A spreadsheet and a data set. Optional: a micro:bit V2 or a Raspberry Pi 5 with a sensor to log own data. | A made-up data set, marked as made up. |
| **D2** The screen mission control needs | Time testers' decisions with two screen layouts. | Paper, slides or a simple web page, a timer, a result sheet with tester numbers only. | Paper only. |
| **D3** Rules or AI? | Compare simple allocation rules with a random search. | Paper and dice, or a spreadsheet, or a short program. | Paper only. |

## Time

Lessons are 75 minutes: build in Lesson 7, test in Lesson 8, data in Lesson 9. A2's run of a whole school day does not fit inside one lesson, so plan who starts and reads it. Build times for the other projects have not been measured **[check]**.

## Open questions for the teacher

1. **A1:** may a kit temperature sensor be used near water, and if so how is it protected? This needs your decision; the guide gives no instruction.
2. **A3, C1, C3:** who checks that the voltage from a cell, a sensor or a battery pack suits the board's input before students connect it?
3. **C1, C3:** which controller and which sensors go on the robot each group gets?
4. **B3 and A1:** are the safety boxes on the project pages enough for your room, or does the school require something more?

## Basis of the sensor notes

The makers' pages could not be opened when this draft was written. Web search results from retailers and a university course page suggest that: the Arduino Starter Kit lists a TMP36 and light sensors but no ultrasonic distance sensor; a VEX V5 distance sensor and line tracker are sold separately from the V5 starter kit; and the Joy-IT "Robot03" is a chassis with two motors and no controller or sensors (that "JIT-ROBOT03" is this product is an assumption). Treat all three as **[check]**.

## Luonnos sivulle (koordinaattorin pyyntö; paikkaa ei ole vielä hyväksytty)

Suljettu laatikko "For teachers: running the projects in Ahjo Makerspace" Mission Projects -sivun loppuun (`jaksot/transatlantic/jakso.json`, lohko `for-teachers`): yksi 70 sanan kappale ja taulukko Project / You need / Fallback. Kaappaukset `box-360.png` ja `box-1280.png`. Sanatarkka teksti on lohkossa; **mitään ei ole hyväksytty**. Sivua ei ole vielä katselmoitu. Jos paikka hylätään, `jakso.json`-muutos perutaan.
