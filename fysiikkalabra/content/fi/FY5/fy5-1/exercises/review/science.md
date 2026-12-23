VERDICT: PASS
CONTENT-HASH: 737900f74c9591b3

## Blocking

## Polish
- content/fi/FY5/fy5-1/exercises/solutions.md:149 — L2-06 Kaava still splits its last row by hand (`m_B r_B \\ &\qquad - m_C r_C`) — write it on one row (carried over, not part of this diff).

## Checked
- Judged the diff only: the L1-07 wording, the `mistakes` of seven tasks, the L3-01 Järkevyys sentence (read from git) and the figure ex-mutteri.
- L1-07: a horizontal string in the plane of the door, pulling towards the hinges, has a line of action through the hinge axis, so the arm is 0 and the moment 0 Nm. The old "oven reunan suuntainen" contradicted the pull towards the hinges; the new text agrees with the correct option and the solution.
- Every mistake value recomputed from its wrong model: L2-01 30 (no angle) and 24,57 (cos 35°); L2-03 23 (signs) and 15 (one force); L2-04 200 (no angle) and 400 (cos 60°); L2-07 27 (0,30 m) and 24,3; L3-01 87,5; L3-02 0,16; L3-03 24 and 0.
- Each feedback names the error that gives its value; no value lies within 5 % of the right answer.
- L3-01: "sama pystysuora voima antaa suurimman momentin, kun kampi on edessä vaakasuorassa" is right (r = d cos of the angle from the horizontal) and replaces an unsupported claim about how hard a cyclist presses.
- ex-mutteri opened: d from the nut's centre to the grip, α between the force and the extension of the handle, as in the task; the arm and the answer are not shown.
- Answers of the seven tasks recomputed: 17,21; 7,0; 230,9; 21,6; 61,87; 1,0; 48; answers.py and exercises.json agree.
- Hash the same at the start and the end.
