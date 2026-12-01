VERDICT: PASS
CONTENT-HASH: 4ddc19b2fcb1d05d

## Blocking

## Polish

## Checked
- The diff changes one symbol in the L2-07 task text: the student's wrong formula is now $f = f_0 \cdot \tfrac{v + v_\text{H}}{v}$, which is the lesson's moving-listener formula. Before, it was the same formula written with $v_\text{L}$.
- solutions.md:175 (L2-07 Periaate) already says "Opiskelija käytti kaavaa, joka koskee liikkuvaa kuulijaa". The task and the solution now say the same thing, so the change fixes an inconsistency and adds none.
- The error is the one the task means: the listener formula used for a moving source. The source formula gives $\lambda = (v - v_\text{L})T_0$ and $f = f_0 v/(v - v_\text{L})$, and the sign is right for an approaching car.
- Recomputed: the student's value is $500 \cdot 370/340 = 544{,}1\,\text{Hz}$, which rounds to the stated 544 Hz. The correct value is $500 \cdot 340/310 = 548{,}39\,\text{Hz}$, which rounds to 548 Hz. This matches answers.py, `answer` 548, `unit` Hz and the solution's 548,4 Hz and "noin 4 Hz liian pieni".
- The tolerance is 0,002, about 1,1 Hz. It fits three significant figures and keeps the student's 544 Hz out.
- The solution's reasonableness estimate, 44 Hz against the actual 48 Hz rise, is right.
- Nothing else in exercises.json, solutions.md or answers.py changed.
- Hash 4ddc19b2fcb1d05d at the start and at the end.
