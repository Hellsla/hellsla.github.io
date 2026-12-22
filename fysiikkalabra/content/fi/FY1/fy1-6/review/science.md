VERDICT: FAIL
CONTENT-HASH: 8133c2d74cbb88d9

## Blocking
- lesson.md:45 (figure same-fall, assets/pics/fy1/fy1-6-same-fall.webp) — **A**: the dashed comparison line above "sama nopeus" touches only the 5 kg ball's arrow tip. The 1 kg tip stops about 8 units short of it at both 1 s and 2 s (tip y ≈ 192 against line 198; 373 against 382). The two arrows are equally long, but the larger ball's arrow starts lower. Read against the line, the light ball looks slower, which is the misconception the figure should refute. The aria-label's "Katkoviiva kulkee molempien nuolten kärkien kautta" is false. — Fix: start both arrows at the same height (for example beside the balls or from their centres) so both tips meet the line. Or remove the dashed lines and that aria sentence. lessons/FY1/fy1-6/figures.py:163–167 has the same offset (y + 13 against y + 21). The picture is shared by all language versions and is teacher-approved, so a new one needs approval.

## Polish
- lesson.md:43 — the text never says that the Moon has no atmosphere, the link that answers the Miksi question. — Add "Kuussa ei ole ilmakehää, joten ilmanvastusta ei ole".
- assets/sims/fy1/fy1-6/sim.js:127 — in vacuum at 4 s the velocity arrow runs about 35 px below the ground line. — Shorten the arrow scale.
- inquiry.json:357 — "en mittauksia" should be "eivät mittauksia".

## Checked
- All numbers recomputed with my own formulas: exp-1 9,81; siirto 11,1; check-2 3,058 s; example 14,715 m/s = 52,97 km/h; exit ticket 4,86, 29,4 and 6,06; retrieval 1,08 m/s. All agree with the texts and lesson-answers.py.
- Example data: least squares through the origin gives 9,78 m/s²; largest deviation 0,043 m/s; drawn line's slope 9,81.
- Air model: my numerical integration gives 10,5 (0,1 kg), 27,5 (1 kg) and 37,5 m/s (10 kg) at 4 s, as in the model answer and the exp-3 capture.
- Experiments: each isolates its varied parameter; simState gives vA and vB (code read, not run in a browser).
- Choices: exactly one correct option each; distractors and feedback are right.
- free-fall figure: positions to scale; arrow lengths measured 1 : 2 : 3,1.
- vt-graph: points, slope triangle and line are right.
- Hero and strobe photo: equal heights, growing gaps; consistent with the captions.
- Conditions of v = gt and Δv = gΔt are stated where used; drag claim has its size and speed condition.
