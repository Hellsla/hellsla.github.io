VERDICT: PASS
CONTENT-HASH: 2ae8b55f2867f4ca

## Blocking
None.

## Polish
- k7 b Kaava: $Q_\text{iv}$ and $Q_1$ are used without being named in Annettu/Kysytty (ilmanvaihto ja käyttövesi; taloon annettu lämpö). One short naming would help a student learning from the solution.
- k7 e Kaava: $Q_1$ is again unnamed there; the three lines (pumppu, öljykattila, päästö) are clear but "päästökerroin" in the last row could be a symbol with its unit.
- k2 b: Sijoitus ends at $-273\,{}^\circ\text{C}$ and Vastaus says "noin $-270$"; the rounding reason is given, but a one-clause bridge ("pyöristetään kahteen merkitsevään") would remove the jump.
- k6 c Kaava: $k$ is introduced as the slope after $P = cm\,\Delta T/\Delta t$; fine, but naming $k$ before its use in the Kuvaajan lukeminen step would read more smoothly.
- k4 a solution: the displayed rounded terms 20 + 400 + 503 sum to 923 kJ, while the answer is 922 kJ (unrounded sum). Show one more digit or say that unrounded values are summed.
- k6 d solution: Given (Annettu) says 7,6 min, Muunnokset uses 7,61 min. State 7,61 min in Annettu too, or say it is the unrounded value.

## Checked
- Delta review of the changed lines only, since the version passed at 75ce231c53960aec; the rest of the exam was not re-read and rests on that pass.
- k4 a: the answer and the units_precision detail now say 922 kJ instead of about 920 kJ. This matches the Substitution line, the stated three significant figures, the answer value 922 in tasks.json and the use of 922 kJ in the following parts.
- k6 d: Conversions and the calculation detail now use 7.61 min, which gives the stated 457 s (7.6 min would give 456 s). The result 316 kJ/kg and the answer of about 320 kJ/kg are unaffected; a student who reads 7.6 min from the graph reaches the same rounded answer.
- Solutions and rubric details agree with each other. No answer is newly disclosed.
- practice.py check FY3/koe is OK. Hash 2ae8b55f2867f4ca matches the packet.
