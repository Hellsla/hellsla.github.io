VERDICT: PASS
CONTENT-HASH: dc92bb68991dad59

Round 2 (delta). I compared HEAD~1 and HEAD field by field in fi, en and fi-easy. Only p-10, p-15, p-19 and p-25 changed, consistently in all three languages. Nothing else in the bank changed.

- **p-15:** the figure is gone. The new situation is a floor heater that warms the air next to it: warm air rises and cooler air sinks in its place. Convection is the right answer, and it is the only correct option. The distractor feedback is now right physics: conduction moves no matter, and radiation travels as electromagnetic radiation. Nothing now says that a fire's warm air flows to the face, so the round-1 contradiction with fy3-12 and p-16 is resolved.
- **p-10 and p-25:** with `tolerance` 0.03, the solutions' rounded answers are accepted. 170 kJ is 2,1 % from 166,5 kJ, and 22 °C is 2,1 % from 22,47 °C (my recomputation gives 22,465 °C). The mistakes are far outside the window: 166500, 0,0015, 50 and 30.
- **p-19:** the mistake value 883238400 = cmΔT · P = 441 619,2 J · 2000 W. That matches the feedback "Kerroit teholla". The answer 220,8 s is unchanged and agrees with my recomputation.

## Blocking
None.

## Polish
- p-15: `comp` still includes "graph", but the task has no figure any more.
- p-15 fi-easy: "Säteilyssä lämpö siirtyy säteilynä" says the same thing twice. The fi and en versions name electromagnetic radiation.
- Polish items from round 1 that are still open: p-9 (mean kinetic energy), p-13 (bonds), p-19 (220 s vs 221 s with two significant figures), and p-22 (insulated vessel not stated in the task).

Checked: the full diff in three languages; my recomputation of p-10, p-19 and p-25 and their tolerance windows; the physics of p-15 and its consistency with p-16; the content hash at the start and at the end.
