VERDICT: PASS
CONTENT-HASH: 6f344b963464a77e

## Blocking

## Polish
- lessons/FY3/fy3-7/sim.js:801 — the code comment says "On a plateau the energy breaks the bonds between particles"; the lesson and guardrail say the energy changes the interactions between particles and raises their interaction energy (part of it is work on the piston) — reword the comment the same way. It is not shown to students.
- lessons/FY3/fy3-7/lesson-answers.py — computes only the retrieval item (pr-lampo). `siirto` (188 W, mistakes 27.8 and 11300) and `check-2` (0.597 kg, mistakes 0.677 and 4.04) have no computed source — add them so a later edit of the task data cannot drift from the answers.

## Checked
- I recomputed every number in one script with my own formulas, and all agree. Worked example: r = 2,34 MJ/kg, +3,7 %, Δm = 133 g. Values in the text: 334 kJ ≈ 4190·80 J; r/s = 6,77; r/(c·100 K) = 5,39. pred-1/pred-2/exp: 1130→565 s, 83,5/167 s, the ratio 6,8 for both masses. Retrieval: 21 s, 0,048 s, 17 kJ. virhe 66,8 kJ. siirto 188 W (2 sig. fig. → 1,9·10² W) and its mistakes. check-2: 0,597/0,677/4,04 kg, check value 0,54 kg, 7,5×. check-3: 264 J, 2,5 kJ, ≈9,6×.
- Conditions: the text says "pure substance at constant pressure" in the theory, formula section, summary and misconception. Q = cmΔT is limited to the rising parts. The worked example states that all the energy goes into the water, and its reasonableness check gives the right direction of the bias (losses → r too large).
- Micro-model wording follows the guardrail everywhere: interaction energy grows, molecules stay intact, and a small part of r is pΔV work (about 7,5 %, so "pieni osa" is right). The ~1700× volume ratio is about right (1600–1700).
- Phase diagram: the melting line has a negative slope (water), and the mountain point is at lower p and lower T. It is labelled as a schematic.
- Heating-curve figure: the ice and steam slopes are 2,0× the water slope if the curve starts at about −30 °C (pixel check). The caption says the plateau lengths are not to scale.
- Saturated vapour, relative humidity and dew point are treated qualitatively, within scope note B 321. The table matches MAFY values. The boiling condition (vapour pressure = external pressure) is correct.
- Simulation: it implements the piecewise model exactly. The piston gives a constant 101 kPa, which justifies the plateau at 100 °C and c_p of steam. The model text states its limits (open pot, rigid vessel) and calls the values model values. simState gives tMelt/tBoil. The slider steps reach 0,25 kg and 2000 W, and exp-1/exp-2 each lock one parameter and vary the other.
- pred-1 to pred-3, virhe, check-1, check-c2: exactly one correct option each. Every distractor is wrong, and its feedback says why correctly. The four option graphs for pred-1 match their options.
- The conclusion model answer, check-3 model answer, criteria and exit ticket agree with the theory.
- Content hash was the same at the start and the end.
