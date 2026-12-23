VERDICT: PASS
CONTENT-HASH: f13ef606b0831274

## Blocking

## Polish
- solutions.md:303 — this Level 1 solution uses sqrt(N) as the random variation of a count without saying so; the rule is first stated in the text of a Level 2 task — say once that the variation of a count N is about sqrt(N) (teacher-approved text, so only with the teacher; carried over).

## Checked
- Read (English): the diff since the passed version (nine new `mistakes` in six tasks); exercises.json in full; the solutions of L1-01, L1-03, L1-04, L1-07, L2-01 and L2-02; answers.py. The other solutions are unchanged and were not read again.
- Answers, units and tolerances are the same as in the Finnish set.
- L1-01 (81.1) and L1-04 (92.33): "the part removed from the beam" is right for a narrow beam whether a photon is absorbed or scattered, and agrees with this set's beta/gamma task.
- All nine values recomputed from the task texts: 100 - 18.896 = 81.104; 18/8 = 2.25; 100 - 7.675 = 92.325; 1215/0.75 = 1620; 1215 - 90 = 1125; 1260/180 = 7.0; lead only 28.358; concrete only 2.859; sum 31.217. All agree.
- The six answers recomputed: 18.9 %, 6.0 mm, 7.67 %, 1530 per min, 6.60 1/s, 0.811 %; the solutions reach the same values.
- The answer check (`flJudge` in templates/virhe.js) answers "no" for all nine, so each feedback can show.
- L2-02: 28.36 is the lead alone, 2.859 the concrete alone (the lead comes first), 31.22 the sum of the shares; each feedback fits its value. L1-03, L1-07 and L2-01 name the error too. None gives the answer away.
