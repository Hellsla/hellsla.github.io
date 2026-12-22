VERDICT: PASS
CONTENT-HASH: 07a093f695fa2c21

## Blocking
None.

## Polish
- fy3-k3 text: "a lightly moving piston" reads oddly; "a freely moving, light piston" or "a frictionless piston" is clearer (friction is negligible is stated anyway).
- fy3-k5a: "when water at $115$ degrees starts to flow" would read better as "$115\,{}^\circ\text{C}$ water".
- fy3-k1 (a): "A measuring device" could be "An instrument" (minor).
- Answer names "pumppu" and "oljy" (k7e) stay Finnish; they are internal keys identical to the Finnish original, so harmless. The solution headings "Yleisiä virheitä" and "Hyväksytään myös" are also kept on purpose because practice.py requires them.
- k4 a solution: the displayed rounded terms 20 + 400 + 503 sum to 923 kJ, while the answer is 922 kJ (unrounded sum). Show one more digit or say that unrounded values are summed.
- k6 d solution: Given says 7.6 min, Conversions uses 7.61 min. State 7.61 min in Given too, or say it is the unrounded value.

## Checked
- Delta review of the changed lines only, since the version passed at 55b5a0bfd2d16188; the rest of the exam was not re-read and rests on that pass.
- k4 a: the answer and the units_precision detail now say 922 kJ instead of about 920 kJ. This matches the Substitution line, the stated three significant figures, the answer value 922 in tasks.json and the use of 922 kJ in the following parts.
- k6 d: Conversions and the calculation detail now use 7.61 min, which gives the stated 457 s (7.6 min would give 456 s). The result 316 kJ/kg and the answer of about 320 kJ/kg are unaffected; a student who reads 7.6 min from the graph reaches the same rounded answer.
- Solutions and rubric details agree with each other. No answer is newly disclosed.
- practice.py check FY3/koe is OK. Hash 07a093f695fa2c21 matches the packet.
