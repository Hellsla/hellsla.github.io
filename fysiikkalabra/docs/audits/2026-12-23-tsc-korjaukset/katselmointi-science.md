VERDICT: PASS

Science review of the text and figure corrections to Transatlantic Space Camp (diff of `claude/tsc-korjaukset` against `main`).

## Critical
None.

## Major
None.

## Minor

1. **`lessons/lesson-06.json` against lessons 8 and 12: the 40 min limit** (fix this one first).
   - Text: "A longer test, up to about 40 min, works only if you write the update while the cups cool and leave the second test for lesson 12."
   - Why: the sum works in lesson 8 (plan 10 min + test 39 min = 49 min of 55 min), but the lesson 8 page still marks "change one thing and test again (10 min)" as Essential and does not say that a long test may skip it. In lesson 12 the new test has 15 min and asks for "at least five tries". Repeating the whole 39 min test there would need about 84 min of a 60 min work part. One round of the changed version only (three cups at once, 13 min) fits, but no page says so.
   - Proposed, lesson 6: "… and leave the second test for lesson 12, where you test only the changed version: three cups at once make one round of 13 min."
   - Proposed, lesson 8, at the end of the new sentence in Step 2: "If your test takes more than about 25 min, write the update while you wait and leave the second test for Lesson 12."
   - Proposed, lesson 12, Step 4, after "at least five tries": "(for a long cooling test, the same number as for version 1)".

2. **`lessons/lesson-06.json`, table row**
   - Text: "A test that fits in 40 min is feasible."
   - Why: true only under the condition in finding 1. The lesson 8 plan gives 25 min.
   - Proposed: "A test that fits in about 25 min is feasible; up to 40 min if you write the update while you wait."

3. **`lessons/lesson-02.json`, simulation instructions**
   - Text: "In the lunar night a thin layer of sand reaches 0 °C before that, so its line is not kept."
   - Why: correct, but "thin" covers most of the slider. With the model's values (k = 0.20 W/(m·K), outside −170 °C) every sand layer up to 12 mm of the 1–15 mm range is dropped, the default 10 mm included.
   - Proposed: "In the lunar night a layer of sand up to 12 mm thick reaches 0 °C before that, …"

4. **`jakso.json`, project A2, fan driver**
   - Text: "a small circuit, for example a transistor or motor-driver module"
   - Why: it can be read as a bare transistor. A bare transistor also needs a base resistor and a diode across the motor, or the voltage spike at switch-off can damage it.
   - Proposed: "a ready-made transistor or motor-driver module that lets the board switch the fan on and off".

5. **`lessons/lesson-05.json`, fault test**
   - Text: "Your partner pulls out one end of one wire and leaves it free"
   - Why: the power is then connected. If the free end belongs to the 5 V wire it is live and can short to GND.
   - Proposed: "… and leaves it free, where it touches no metal, …"

6. **`lessons/lesson-10.json`, power budget**
   - Text: "Find a plan that gives both the cabin heater and the radio more power than in your first plan."
   - Why: the spare power is only 60 W. A team whose first plan already gave all of it to these two cannot solve the task.
   - Proposed: add "If they already have all the spare power, say why no such plan exists."

7. **`lessons/lesson-11.json`, example canvas**
   - Text: "Needs a USB power supply in the greenhouse"
   - Why: it suggests a mains adapter in a damp place, against the course's own safety rule.
   - Proposed: "Needs a USB power bank that someone charges".

## Checked
- Every changed line of the 27 files, read against the text around it and related lessons.
- **Recomputed with a script:**
  - Motiva: 3100/12 = 258, so about 260 kWh a month; the lesson's 320 kWh is more.
  - Orbit: T = 13.92 h, 24/13.92 = 1.72.
  - kA = 6.60·10⁻⁴ W·m/K; the corrected unit is right.
  - Build C: three switches at threshold 400 (15:00, 16:00, 19:00) and one at 300 (20:00).
  - Logger: 41 and 11 readings. LED: 330 Ω gives 9.1 mA. Divider with 10 kΩ.
  - Lesson 6: 39, 90 and 30 min. Lesson 13: 4.2 against 1.7, a factor of 2.4.
  - Project C1: 6.0 cm is an upper estimate; even braking gives 4.0 cm.
  - Lesson 8: the warmer room alone would shrink the 5.5 K gap to about 4.5 K, not 3.5 K, so the new caution is justified.
- **A3 figure:** one wire from each end of the panel; voltmeter and load resistor in parallel; the circuit is closed. Alt text, caption and P = U²/R agree.
- **Other figures (before-and-after sheets):** A2 fan wire, B1 height arrow between the sensors' feet, B2 gap, C2 routes and C2 card (no route enters an obstacle), lesson 10 bars (480, 540, 600, 1400 W), lesson 15 caption.
- **Electronics and safety:** series resistor and LED order, serial-monitor lines, power off before a wire is moved, water never above 50 °C, stairs only in B1, the 100 g mass low.
- **Statistics:** the lesson 12 rule (both ranges, right direction) agrees with its figure and exercises; percentage points; the die rule in D3 gives each user the same chance.
- **Sources opened on 23 December 2026:** Motiva (50 m², district heating, one resident, 3100 kWh a year) and NASA (Artemis II, 1–10 April 2026, four people). The Pale Blue Dot crop matches its new alt text.

## Could not check
- The pages in a browser: Playwright was not available, so figures were judged from the before-and-after sheets and the SVG source.
- The ADRAS-J distances and the Electron motor power at their sources. The new wording claims no more than the course's own source notes.
- "The national table book for physics" as a description of the MAFY tables. Lesson 14 already uses the same words.

## Round 2

Delta review of the wording fixes in `KATSELMOINTIKORJAUKSET.md`, read in the sources (uncommitted changes in ten files). Verdict: PASS. No Critical or Major findings.

**Round 1 findings**
- Fixed: 1 and 2 (test times), 4 (fan driver), 5 (loose wire), 6 (power budget), 7 (greenhouse supply).
- Left as it was: 3 (sand up to 12 mm thick). The published sentence is true, so this does not block.

**Checked**
- **Lesson 5 fault test:** the power is off when the wire is pulled out and when it is put back; the free end touches no metal; no wire moves to another pin. Build C has no wire or power step. The challenge text and the numbered steps agree.
- **Test times:** lessons 6, 8 and 12 now give the same rule. In lesson 8, 10 min + 39 min = 49 min fits the 55 min. In lesson 12 the changed version alone, three cups at once, takes 13 min of the 15 min.
- **Project A2:** a ready-made driver module, never a fan straight on a board pin, and the teacher checks the wiring. Correct.
- **Lesson 10:** if the 60 W of spare power is already on the heater and the radio, every other system is at its minimum, so no better plan for both exists. Correct.
- **Project A1 question:** lessons 2 and 6 now ask the same question as the project page. **Lesson 13:** checking against the record of the version reported is right. **D3:** the two rules are described correctly.
- All changed JSON files parse.

**Minor**
1. `lessons/lesson-02.json`, line 1043 (unchanged text): "you repeat the test with your own materials and thicknesses" no longer agrees with the A1 question. Proposed: "you repeat the test with your own materials".
2. `lessons/lesson-16.json`: "Use your final Mission Log entry too; it is not part of the 75 min." Now "it" seems to mean the entry, which is written in the lesson. Proposed: "Do this at home, after the lesson; it is not part of the 75 min. Use your final Mission Log entry, your Mission Log, …"
3. `lessons/lesson-12.json`, Step 3 (unchanged text): repeating version 1 "in about five of your twenty minutes" is too short for a cooling test, which takes 13 min a round. Proposed: add "(for a cooling test, put a version 1 cup beside the version 2 cups instead)".
4. `lessons/lesson-11.json`, cost calculator (unchanged text): the example logger now needs a power bank, but the 21.00 EUR total has none. Proposed: "Needs a USB power bank that someone charges (not in the cost table);".

**Could not check:** the pages in a browser, as in round 1.
