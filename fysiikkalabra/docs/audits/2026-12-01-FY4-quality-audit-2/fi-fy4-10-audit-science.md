VERDICT: PASS
CONTENT-HASH: b8482498f955dae5

## Blocking

## Polish
- lesson.md:184 — "lyöntipallo voi jäädä hiukan liikkeeseen" understates the effect: a cue ball that rolls when it hits keeps its spin, and friction brings it forward again (about 2/7 v). — Say that the ball stops when it slides without spinning as it hits; a rolling ball goes on forward.
- inquiry.json simulaatio.calc — "Liikemäärän säilymistä ei ole kirjoitettu malliin": model.js sets the common velocity from the total momentum when the gliders stick. The relative velocity is then about 0, so no number changes. — Add "paitsi tarttumishetken yhteinen nopeus", or keep (C).
- lesson-answers.py:852 — The comment says Verlet, but model.js uses RK4. The results agree. — Align the comment.

## Checked
- I recomputed every number with my own formulas: kertaus, pred-1 (distractor v/√2 = 0,424), Kaava 0,072→0,036 J, example 1,14→1,1 m/s, 38,3→32,5 kJ (15 %), virhe 0,025/0,475, siirto 1,0 with mistakes 2,4, 0,706 (relative-speed reading right) and 5,76, check-2 0,15 with mistakes 0,60 and 0,20, spring 0,24 J.
- model.js run in node at every experiment's values. tarra: v' 0,40/0,30/0,24 and E_k' 0,048/0,036/0,029. kimmoisa: (0,20, 0,80), (0, 0,60), (−0,12, 0,48). rajahdys: ∓0,632/1,265. p_kok' is 0,240 every time and E_k+E_p+E_sis = E0. These match every feedback and model answer.
- The experiments lock type, m1, v1 and v2 and vary only m2. simState gives u1, u2, pJ and EkJ.
- Every prediction and check has exactly one correct option, and the distractors' feedback is right.
- The conservation condition (external impulse negligible) is stated everywhere it is used. The derivation from the third law covers a varying force.
- Figures: in tarra (to scale) the momentum arrow keeps its length and v is halved. In tyypit the momenta are equal before and after, and in the explosion equal and opposite. In vuorovaikutus the directions of F and −F and the equal Δp arrows are right.
- Scope: 1D only. Energy goes into internal energy, never "lämmöksi".

## Scores
- Dimension 1 (physics correctness): 5 — every number, model and the simulation's output checked independently.
- Dimension 6, physics (consistency): 5 — the condition, signs and energy statements agree across theory, inquiry, sim boxes and exit ticket.
- Findings: three Minor, none A/B.
