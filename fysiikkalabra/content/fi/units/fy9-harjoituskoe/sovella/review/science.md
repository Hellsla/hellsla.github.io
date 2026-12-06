VERDICT: PASS
CONTENT-HASH: e566f8d01939bc1e

## Blocking
None.

## Polish
- s11 d, model answer (fi, en, fi-easy): the argument "jos renkaan oma kenttä pitäisi kokonaisvuon vakiona, virran syy katoaisi" holds because the ring has resistance ($RI = -\Delta\Phi/\Delta t$, so a nonzero current needs a changing flux). One clause that names the resistance would keep a student from carrying it over to a superconducting ring, which does keep its flux constant. Not an error at this level (C).
- s11 c: the substitution shows $e_0' = 1{,}88\,\text{mV}$ from the rounded $B_0 = 19\,\text{mT}$; the reasonableness line gives the same value straight as $e_0/N = 1{,}875\,\text{mV}$. Both round to $1{,}9\,\text{mV}$, so they agree. You could say once that both routes give the same value.

## Checked
- I recomputed everything in my own script from the task text: $A = 3{,}14 \cdot 10^{-4}\,\text{m}^2$, $\omega = 314\,\text{s}^{-1}$ and $B_0 = 18{,}998\,\text{mT}$, which gives 19 mT (answers.py: 18,998; tasks.json: 19.0). $R = 1{,}665\,\text{m}\Omega$ and $e_0' = 1{,}875\,\text{mV}$. $P = e_0'^2/(2R) = 1{,}056\,\text{mW}$ (answers.py 1,056; tasks.json 1.06), and the solution's rounded chain gives 1,058. $I_\text{eff} = 0{,}796\,\text{A}$. With $R = 1{,}7\,\text{m}\Omega$, P = 1,03 mW, which is inside the relative tolerance of 0,06. The peak-voltage mistake gives 2,1 mW (twice the answer). The ratio to the Earth's field is 380, so "about 400" holds.
- Model assumptions are adequate. I checked the ring's self-inductance: $\omega L/R \approx 0{,}007$. The ring's own field at its centre is about $0{,}4\,\%$ of $B_0$. So "own field neglected" and "own field small" are both true. The ring's heat capacity (≈ 0,15 J/K) makes "lämpenee hitaasti" true.
- Signs: with the normal pointing up, $e = -NA\,\Delta B/\Delta t = -0{,}75\,\text{V}\cos(2\pi f t)$. That makes it negative while B grows. The figure code (B sine 19 mT, e = −0,75 cos, dashed lines at 5/15/25/35 ms (zeros) and 10/30 ms (peaks)) matches the text and the alt text. The sign convention is left free in the rubric.
- Lenz: B points up and grows, so the induced field inside the ring points down. That means the current circulates clockwise seen from above. This is correct in all three languages, as are the reversal when B decreases and the energy coming from the supply of the field coil. The common-mistake line ("vastustaa muutosta, ei kenttää") is correct.
- rms power: the mean power uses $e_0'/\sqrt2$, which is right for the ring's resistive load. Units and conversions are correct. Two significant figures are justified for a and c.
- Rubric: 3 + 4 + 4 + 4 = 15 p. Every criterion asks only what its part asks, and the alternative routes ($I^2R$, $eI$, T units, direction without the word "myötäpäivään") are accepted. Nothing is presented as measured data (source_note). The scope is FY6–FY7 (fy6-3/6-6, fy7-5…7-7).
- en and fi-easy s11: the same numbers, signs and direction as fi.
- unit.md, unit.json and teacher.md agree on the counts: 12 tasks, answer 7, Osa II 4 of 8, 20 + 60 + 40 = 120 p.
- The hash is the same at the start and the end.
