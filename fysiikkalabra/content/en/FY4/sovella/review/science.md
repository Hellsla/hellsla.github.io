VERDICT: PASS
CONTENT-HASH: 7e187dbd3d8eab8a

## Blocking

## Polish
Carried over (text unchanged):
- solutions.md:420, fy4-s3 d, Principle — "changes only when a force acts on it (Newton's first law)" — "only when the net force on it is not zero".
- solutions.md:416, fy4-s3 c, Reasonableness — "typical for a rear-end collision" and "the body can withstand it" have no basis in the task or a source — leave the two claims out.

## Checked
- Delta only: one comma in the description of the figure fy4-s3-collision ("At the bottom, right after the collision:"). A git diff against the commit of the previous report shows no other change in tasks.json, solutions.md, answers.py or figures.py.
- The comma removes a wrong reading ("bottom right"): the lower picture is the moment right after the collision, as in figures.py and the Finnish description.
- The description agrees with the physics, recomputed: $v' = 7.86\,\text{m/s}$ is smaller than $v_\text{B} = 13.64\,\text{m/s}$, and $p' = p_\text{B} = 23\,191\,\text{kg}\cdot\text{m/s}$, so the velocity arrow is shorter and the momentum arrows are equally long.
- answers.py runs and gives the same values.
- The previous polish item on fy4-s2 c (Formula) is dropped: the formula now starts from the energy principle.
- Everything else stands on the previous PASS. Captures: none opened.
- Hash 7e187dbd3d8eab8a at the start and the end.
