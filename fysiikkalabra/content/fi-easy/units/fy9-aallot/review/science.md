VERDICT: PASS
CONTENT-HASH: a84da396a8462853

Full review, round 1: unit.md, unit.json, inquiry.json, teacher.md, sovella/tasks.json, sovella/solutions.md, answers.py, figures.py. The packet hash was 62877ee197d295f5. Commit 3b8d012fce then changed the `ominais` legend back to "S solmu, K kupu" and reworded the s3 graph aria-labels in figures.json. Neither change touches the physics, so this report is for the current hash.

## Blocking
None.

## Polish
- [Minor] unit.md Ydinajatus: "Ääni on pitkittäinen paineaalto. Siinä ilman paine muuttuu aallon kulkusuunnassa." The sentence is true, but it does not say what *pitkittäinen* means. That meaning is that the air particles vibrate along the direction of travel. Suggest: "Siinä ilman hiukkaset värähtelevät aallon kulkusuunnassa, ja paine vaihtelee." (category C, not an error)
- [Minor] s3 c: the rubric accepts $g$ from $9{,}6$ to $10{,}0\,\text{m/s}^2$, but the answer field allows only ±2 % around $9{,}78$, which is about $9{,}58$ to $9{,}98$. A long-check field would reject $10{,}0$ even though the rubric accepts it. Either widen the tolerance to about 3 % or narrow the rubric range.

## Checked
- Recomputed in one script with my own formulas: every answer, mistake value and quoted intermediate of the inquiry and of s1 to s8 matches.
- s3: least-squares fit $k = 4{,}040\,\text{s}^2/\text{m}$, $b = 0{,}055\,\text{s}^2$. The line passes $(0{,}10;\ 0{,}459)$ and $(0{,}90;\ 3{,}691)$, as figures.py and the solution read it. Forcing the line through the origin gives $g = 9{,}58$, as the common-mistake row says.
- Points per part and per task add up to 120, the same split teacher.md states. Every rubric criterion asks only what its part gives and asks. The "Hyväksytään myös" methods are correct.
- Exactly one correct option in each prediction and each Sovella choice. Every distractor is wrong, and its feedback is right.
- The model answer to tarkistus-3 gives the right mechanism (the spring force does not depend on the mass, the pendulum's restoring force does) and states the small-angle condition.
- The `pilli` figure is to scale ($\lambda_\text{ilma}$ 46,5 px out of 400 px per metre, $\lambda_\text{vesi}$ 200 px). From the catalog, the data of fy5-10/yt-kuvaaja ($T = 0{,}40\,\text{s}$), fy5-12/ruudukko-tehtava (12 and 5 squares of $0{,}50\,\text{m}$) and fy5-13/kuvio-tehtava ($1{,}20\,\text{m}$, 4 loops) match their tasks.
- The diff from 9c23ec6e is physics-neutral or correct: the antinode and eigenfrequency definitions, $I = P/(4\pi r^2)$ with its no-reflection condition, the beat definition, "kun teho kaksinkertaistuu → +3 dB".
- Scope: FY5 contents, with the FY4 energy principle in s6. No later-course physics.
