VERDICT: FAIL
CONTENT-HASH: 02a114085dad4f89

## Blocking
- inquiry.json:552–558 — **A** (scope and assessment, `tarkistus-3`, new in this round): the check is `"core": true`, but its last question (60°), the model answer and the criterion "Lasken Malusin lailla, että läpi pääsee 12,5 %" need Malus's law. The scope notes keep the core path qualitative and Malus's law as an extension; the lesson says the same (`contribution` "Laskut ovat syventävä osa"; lesson.md, Kaava), and the law is taught only in the optional `teoria-kaava`. A core student cannot meet the criterion, and the prompt does not ask for the law. The physics and the number are right. — Remove the last question, the last sentences of the model answer ("Ensimmäinen ihanteellinen … 12,5 %") and the last two criteria. Or keep the question but have the share read from the table of koe 2 (60° → 12,5 %), and change the model answer and the last criterion to match. Correct the translations the same way.

## Polish
- inquiry.json:94, :326 and lesson.md:199 — "aluksi hitaasti ja sitten nopeammin" leaves out that the decrease slows again near 90°, as the option's graph and the corrected `johtopaatos` model answer show. Add "ja lopussa taas hitaammin".
- assets/sims/fy7/fy7-15/sim.js:19 — with two polarisers the readout "Läpäisysuuntien välinen kulma" is |θ3 − θ1|: at θ3 = 180° it reads 180° although the axes coincide (cos² = 1,000 is right). Show min(d, 180° − d).
- lessons/FY7/fy7-15/lesson-answers.py:39 — the comment says "≈ 359 lx"; the code gives 360,7 lx.

## Checked
- Round 1's blocking item is fixed: drops of 12,5, 25 and 12,5 percentage points are right.
- All numbers recomputed in one script: cos² values, Brewster 53,1°/56,3°, α2 36,9°, example 282 W/m², `virhe` 25 W/m², `siirto` 2,128 m, laser 2,066 mW, every mistake value.
- `sovitus`: least squares gives A = 360,7 lx, B = 14,6 lx, ΔA = 2,4 lx.
- New koe 1 varies θ1 only; I1 = 50,0 % at 0°, 45°, 90°, so it can refute the orientation option.
- Simulation's own `state()` run at twelve settings: all follow the model; assumptions stated.
- koe 2 and koe 3 lock the right parameters; feedback numbers match.
- Choice tasks: exactly one correct option each, distractors wrong.
- Worked example and numeric solutions: symbolic first, rounding justified, real checks.
- Figures viewed: components, Brewster, glare, sheets, phone scene; physics correct.
- Theory, summary, 3D and sunglasses answers and exit ticket agree.
