VERDICT: PASS
CONTENT-HASH: c8437a8e3387cbf1

## Blocking
None.

## Polish
- fy4-k6 e: the task asks "kumpaa menetelmää kannattaisi parantaa", but the model answer first says the video is the limiting one (about 14 %) and then ends with "kumpaakin voi parantaa". Take one side, the video, and give the reason (14 % against about 5 %). Then the criterion "perusteltu ehdotus" has a definite target.
- fy4-k6 c: integrating the force curve over nine points by trapezoids takes a lot of hand arithmetic for 5 p, and it is the only route to a part that comes before d and e. The task is still answerable and the "Hyväksytään myös" range is generous. Consider telling the student that counting grid squares is enough, or give a coarser table.
- fy4-k7 source_note: "todellisissa kypärästandardeissa … vastaavat näitä" is a claim about real standards. The science reviewer should confirm it or the sentence should be softened.
- fy4-k2 d: 3 p for ΣF and a "why larger" explanation is fine, but the explanation criterion carries only 1 p. This is acceptable as it is.
- fy4-k5 d and fy4-k3 d both name "Newtonin lakien avulla" in the prompt. This does not name a formula, so it is acceptable. It is a mild cue in Osa 2 tasks.

## Checked
- Structure: Osa 1 has 10 items (2 p each) over the chapters. Osa 2 offers 4 tasks of 15 p, choose 2. Osa 3 offers 2 tasks of 20 p, choose 1. The maximum is 70 p, as in the guidelines. The answer positions in Osa 1 are spread out (B, D, A, C, A, B, C, B, C, D).
- Osa 1 tests understanding. It has graph choice, a rest-versus-motion conception, Newton III, a lift, a force diagram, static friction, scaling, impulse from a graph, the energy share in a collision and an airbag. The distractors are real misconceptions, and each solution's Perustelu says why the tempting wrong option fails.
- Osa 2 gives the student any two tasks and still meets the core: a graph from data and a fit (k2), an explanation and a force diagram (k3, k5), measurement uncertainty (k4), and the main quantitative models. The first part of each task is accessible.
- Osa 3 differs in kind: k6 is experimental and data-driven, and k7 is a technological judgement with numbers. The first part of each is easy. Each ends with evaluation: validity, uncertainty, margin, and what the test does not show. No prompt names the formula or the model. The k7 d method (speed and stopping distance, or the 1.6 ratio) is left for the student to choose.
- Rubrics: the points sum correctly, and nothing earns points for irrelevant items. A propagated error loses points once (intro and the k6 d "own value" rule). Alternative methods are accepted.
- Model solutions follow the seven-step form: Annettu through Järkevyys, symbolic before numeric, with the diagram or principle first in k3 and k7. Yleisiä virheitä are real (milliseconds not converted, the missing weight impulse, a "liikevoima").
- Workload: about 120 min for 20 p + 30 p + 20 p. No part needs long arithmetic apart from the k6 c integration (see Polish).
- Not judged here: figure legibility (visual), and the numbers (science; answers.py output matches the solutions).
- Delta check 88.4b: fy4-k6 b model answer now "noin hetkestä $0{,}34\,\text{s}$ alkaen" (decimal comma, LaTeX unit kept). Git diff shows only that one word; the line from 1100 N at 0.30 s to 600 N at 0.35 s crosses 687 N at 0.341 s. No other mention of 0,33 s in tasks, rubric or figure. `practice.py check FY4/koe` is OK in fi, en and fi-easy.
