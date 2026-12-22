VERDICT: PASS
CONTENT-HASH: 05b279ee6a53ec00

Mode: delta review (task 88.4b, correction B 535) on top of the full review of the English translation at hash c6ea142b2952992d.

## Blocking
None.

## Polish
- fy2-k6: "at 3 o'clock", "at 18 o'clock": "at 3:00", "at 18:00" are clearer.
- fy2-k6 b, c: "the power of wind power": "wind power output".
- fy2-k7 c: "an electric bicycle that goes by the motor"; "driven by the motor alone" is clearer.

## Checked
- Structure, by script: tasks.json has the same keys, sections, choose rules, points, criteria, `correct` indices, answers, units and tolerances as the Finnish; every number in every string agrees. solutions.md has 364 non-empty lines in both, with equal numbers line by line.
- Meaning: every statement, option, criterion and solution step read against the Finnish. No condition, causal claim or truth value changed; each choice item has exactly one correct option.
- Own recomputation: k1 54 kJ; 50 and 60 Wh; 70 %; 12.5 MW. k2 38.4 and 42.7 kWh, 3.88 h, 5.12 €, loss 4.3 kWh. k3 4484 and 1686 kg; 8538 and 5328 kg CO2. k4 5325 kWh, 35.5 %, 0.608 kW, 10.1 %; differences 20 and 440 against 40 kWh. k5 175.2 GWh, 8176 houses. k6 production 13 700, 12 300, 11 600 MW; net import -3500, 500, 1900 MW; 40.9 % and 7.8 %; 69.6 GWh, 4640 houses; 23.7 and 34.7 TWh. k7 2.16 MJ, 4.8 bananas, 2.67 h (3.3 h without the efficiency). All agree with the text and answers.py.
- Physics wording: conservation, efficiency, power against energy, greenhouse effect, biogenic and fossil carbon, and the uncertainty of a difference are correct and within FY2 scope.
- Figure text and aria-label are in English and match the data. `practice.py check` OK.
- The items above are from the full review at c6ea142b2952992d; the delta does not touch them.
- Delta: the diff against origin/main and HEAD has exactly two changed lines, both as approved. k6 d Answer "varies strongly during the day, as the table shows" fits 5600, 2100 and 900 MW of about 9000 MW. k5 b third criterion "Part of the heat escapes" fits the 30 % not recovered and the model answer. Both earlier Polish items are resolved.
- No other text, answer, rubric or figure text contradicts the changes; numbers, LaTeX units and points are unchanged. `practice.py check FY2/koe` OK in all three languages.
- Hash 05b279ee6a53ec00 at start and end.
