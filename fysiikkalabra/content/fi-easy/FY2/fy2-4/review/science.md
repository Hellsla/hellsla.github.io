VERDICT: PASS
CONTENT-HASH: 900e6f47f527d364

## Blocking
None.

## Polish
- inquiry.json:11 (`prior`) — "Kun energia muuttuu muodosta toiseen, osa siitä päätyy lämpöenergiaksi" is stated without a condition, unlike fy2-2's "Monissa todellisissa energianmuunnoksissa" — add "usein". Not blocking: the built page does not show this list (its prior-knowledge rows come from the curriculum and say "often").

## Checked
- Full review: lesson, inquiry, exit ticket, lesson-answers.py, sim-spec and sim.js.
- Recomputed in one script: 5/95 J, 60 W and 10 W for 3 W of light, 36 kJ, 15/45 kW, 75 %, 2/38 W, 250 W, 80 %, 30 % (wrong way 330 %), 70 %, 50/150 W and the mistake values.
- Simulation run in the built page: engine 60 kW and lamp 40 W at 10, 20 and 30 s give E_a : E_o = 25 % and 5 %, E_h : E_o = 75 %; only t varies.
- Changed code moves the P_o label only; the physics is untouched and no assertion was loosened.
- Constant efficiency, the load dependence and "model values, not measurements" are stated in the model box and the experiments.
- Efficiency at most 100 %, heater almost 100 %, heat engine and heat pump agree with the guardrails; no Carnot limit or chain product.
- P_a/P_o = E_a/E_o is given with its condition (constant power).
- Figures: arrow widths agree with 5 %, 30 % and the option values seen.
- One correct option in every choice item; the feedback is right.
- Hash the same at the start and the end.
