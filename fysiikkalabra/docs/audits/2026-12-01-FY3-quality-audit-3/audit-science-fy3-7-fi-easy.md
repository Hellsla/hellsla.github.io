VERDICT: PASS
CONTENT-HASH: 1dfb1a574333e934

## Blocking

## Polish
- inquiry.json:check-2 solution — calls "$1500\,\text{W}$" a three-figure value, but under the house rule it has four. The limiting datum is $15{,}0\,\text{min}$; name that instead. The answer is unchanged. (Minor)
- lesson.md:105 — "Kaasussa hiukkaset … törmäilevät vain harvoin": gas molecules collide very often. Better: "vuorovaikuttavat toisiinsa vain törmätessään". (Minor)
- lesson.md:183 — "Vakiopaineessa lämpötila ei muutu" leaves out "puhtaan aineen", which lines 119, 273 and 277 include. Add it. (Minor)
- lessons/FY3/fy3-7/lesson-answers.py — it computes only the retrieval item. Add the example, siirto, check-2, the pred durations and the check-3 values. All of them are correct. (Minor)
- sim.js header comment — "breaks the bonds between particles" goes against the guardrail wording. Use "kasvattaa vuorovaikutusenergiaa". (Minor)

## Checked
- Recomputed every number in one script. All agree: 167 kJ, $r/s = 6{,}77$, 5,39×, 79,7 K, the example (2,34 MJ/kg, 3,7 %, 133 g), 21 s and 0,048 s, 1130/565/83,5/167 s, 66,8 kJ, 188 W and both mistakes, 0,597 kg and both mistakes, 264 J, 2,5 kJ, 9,6×.
- Worked example: symbolic first, three figures justified, and the loss bias goes in the right direction.
- Heating curve: the ice and steam slopes are each 2,0× the water slope, matching $c$. The plateaus are marked as not to scale.
- Phase diagram: the melting line has a negative slope, and the 100 °C and mountain points lie on the vaporization curve.
- Micro model: interaction energy rather than kinetic energy, molecules stay intact, and the expansion work is a small part (about 8 %). This matches the guardrails.
- Pure substance and constant pressure are stated in the theory, summary and misconception section. Pressure cooker and mountain are correct.
- Every choice item has exactly one correct option, and each distractor's feedback is correct.
- Sim: implements the piecewise $Q = Pt$ model with $c_p$ for steam. The piston and 101 kPa are stated, with the open and rigid-vessel limits. simState gives tMelt and tBoil. exp-1 and exp-2 each isolate the parameter they vary.
- The simulation's durations are called model values, not measurements.
- Within FY3 scope. Exit ticket consistent.

## Scores
- 1 Physics and mathematical correctness: 4 — every number and figure is correct. Only Minor imprecisions remain.
- 6 (physics): 4 — the simulation's model, its limits and its model-value status are stated. The example's invented data is labelled and its bias reasoned correctly. There is no uncertainty estimate.
- Findings: five, all Minor. None Critical or Major.
