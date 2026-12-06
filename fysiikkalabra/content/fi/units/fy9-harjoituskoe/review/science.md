VERDICT: PASS
CONTENT-HASH: e566f8d01939bc1e

## Blocking
None.

## Polish
- s11 d model answer (all languages): "jos renkaan oma kenttä pitäisi kokonaisvuon vakiona, virran syy katoaisi" holds because the ring has resistance ($RI = -\Delta\Phi/\Delta t$). A superconducting ring would keep its flux constant. Naming the resistance in one clause would prevent that transfer (C).
- s11 c: e0' = 1,88 mV (substitution) and 0,75 V/400 = 1,875 mV (reasonableness) agree. You could say so once.

## Checked
- I recomputed everything in my own script. B0 = 18,998 mT, so 19 mT (answers.py agrees; tasks.json 19.0). R = 1,665 mΩ, e0' = 1,875 mV and P = e0'²/(2R) = 1,056 mW (tasks.json 1.06; rounded chain 1,058). I_eff = 0,796 A. With R = 1,7 mΩ, P = 1,03 mW, which is within the relative tolerance of 0,06. The peak-voltage mistake gives 2,1 mW. The ratio to the Earth's field is 380 (≈ 400).
- Model: ωL/R ≈ 0,007, and the ring's own field at its centre is ≈ 0,4 % of B0. So neglecting it is justified and "oma kenttä on pieni" is true.
- Signs: with the normal pointing up, e = −0,75 V·cos(2πft). That is negative while B grows. The figure code (sine 19 mT, −0,75 cos, dashed lines at B's extrema and zeros) and the alt text match it.
- Lenz: B points up and grows, so the induced field points down inside the ring. The current is therefore clockwise seen from above, which is correct in fi, en and fi-easy. Also correct: the reversal when B falls, the energy coming from the supply of the field coil, and the "muutos, ei kenttä" mistake line.
- The mean power with e0'/√2 is right for a resistive ring. Units and conversions are correct, and two significant figures are justified for a and c.
- Rubric: 3 + 4 + 4 + 4 = 15 p. Each criterion asks only what its part asks, and the alternatives (I²R, eI, T units, direction without "myötäpäivään") are accepted. Nothing is presented as measured. Scope: FY6–FY7.
- en and fi-easy s11 have the same numbers, signs and direction as fi.
- unit.md, unit.json and teacher.md agree: 12 tasks, answer 7, Osa II 4 of 8, 20 + 60 + 40 = 120 p.
- The unit hash is the same at the start and the end.
