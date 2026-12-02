AUDIT (pedagogy, full) fy1-2 lesson. Hash at start and end: afa411dcc776f0f4. No screenshots in the packet ("none yet"), so figure legibility and the 360 px look were not judged; the figure alt texts and captions were.

## Critical
none

## Major
1. **Evidence for prediction 1 is shown before the experiment that should reveal it.**
   Evidence: activity order is `simulaatio`, `koe-1`, `voyager-malli`, `koe-2`; ennuste-1 is revealed `after koe-2`. The `voyager-malli` table already lists `t (h)` as 16,5 / 18,3 / 20,1 / 21,9, which is the answer to ennuste-1 ("kymmeniä tunteja"). Koe 2 then only repeats two rows of that table.
   Fix: move `voyager-malli` after `koe-2`, or drop the `t` column and the 2026 row from it until koe-2 is done.
2. **The investigation confirms arithmetic and cannot surprise.**
   Evidence: ennuste-2 gives "33 s for 10^7 km" and asks for 10^9 km. Koe-1's sim shows 33,4 / 334 / 3340 s, which is just t = d/c. Ennuste-1 states "yli sata kertaa kauempana", so 100 x 8 min decides it. No option is plausible to someone who multiplies.
   Fix: make one prediction about something the student must argue. For example, which of km, AU or light-hours gives the smallest number for Voyager, or what happens to the number when the unit is changed. Cut koe-1 or merge it with koe-2.
3. **The lesson never teaches unit analysis, yet four exercises depend on it.**
   Evidence: lesson.md has no "yksikkötarkastelu" or "yksiköt kerrotaan ja jaetaan" section. L1-08, L1-09, L2-07 and L3-04 (exponents a, b, c from units) assume it.
   Fix: add a short subsection under Kaava, "Yksikkö kertoo kaavan oikeellisuuden", with one worked unit check (m/s · s = m) and a figure or table.

## Minor
- The "Merkitsevät numerot" paragraph is about 150 words with six ideas and no figure ("Ensimmäisestä nollasta eroavasta numerosta alkaen ... luvussa 230 V on kolme"). Split it in two and add a small digit-marking figure.
- Only the multiplication and division rule for significant figures is taught. fy1-5's worked example (119,0 AU + 25,89 AU, "pyöristetään kymmenesosiin") and fy1-2 L1-04 (13,6 − 2,0) need the addition rule. Add one sentence.
- Check `merkitsevat` ("4,50296·10^9 km → 4,50·10^9 km") repeats the worked example's Neptune result. `tarkistus-3`'s model answer repeats it too. Use a different planet.
- `check-c2` (9,5 AU, option "Noin 8,3 min, koska valon nopeus on sama") repeats ennuste-1's misconception and answer pattern. Change the content or replace it with a unit-analysis check.
- Koe-1 asks the student to set the slider so that it reads "täsmälleen n = 8,00". This is fiddly on a phone. Use a step slider or jump buttons.
- The Kibble-balance caption introduces "Planckin vakion" with no explanation, and the photo teaches nothing about units. Cut it or write one explaining sentence.
- `## Kaava: Yksikkömuunnokset` also holds AU, light year and t = s/c. Split it, or rename the section.
- The exit ticket tests suure/yksikkö and prefix conversion only. It does not test AU or light travel time, which is the opening question.
- In `voyager-malli` the correct option is three times as long as the distractors. Shorten it.

## Scores
- 2 Conceptual clarity: 3. The core is clear with figures, but the unit-analysis step is missing and significant figures have no picture.
- 3 Pedagogical effectiveness: 3. The stages are all there, but the predictions are arithmetic and the evidence for ennuste-1 is disclosed early.
- 4 Exercise quality (lesson-embedded tasks): 4. Distractors are misconception-based and the siirto hints are progressive; the exercise set is scored in its own report.
- 5 YO readiness: 4. There is a transfer task and an explain task, but little interpretation of source material.
- 6 Experimental reasoning: 3. The data are labelled model values, but the student only reads them; there is no uncertainty and no real measurement.
