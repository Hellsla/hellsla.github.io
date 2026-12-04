VERDICT: PASS
CONTENT-HASH: 41028175406a58f6

## Blocking
None.

## Polish
- Taitopolku tasks `tangentti-nopeus` and `tyo-pinta-ala` give the graph points in the prompt and show no figure, so they rehearse the arithmetic (cm to m, trapezoid) but not reading a tangent or an area off a drawn graph. Acceptable as the guided first step; a small figure in one of them would practise the skill the unit text teaches ("tangentti luetaan tangentin pisteistä, ei mittauspisteistä").
- `tangentti-nopeus`: the 124,3 and 1,243 mistake feedbacks say the same thing; the first could name the cm/s unit slip ("tulos on cm/s, ei m/s") so each wrong value repairs its own error.
- Prompts in the ten tasks that still signal the method (carried from round 3, not Blocking because the parts still demand choices): s10 b ("laske matka kuvaajan pinta-alana"), s7 a, s8 a, s9 a, s6 b. For s10 b "Kuinka pitkän matkan auto kulkee ... Perustele menetelmä" would match the intro's "päätä itse".
- The intro does not say the ten tasks are a pool; teacher.md sequences them, so one short sentence would match it.
- Variety: five tasks are slope-from-linearised-graph and three ask about systematic error; s9 and s10 now widen this with the calculated column, area and validity range.

## Checked
- Round 5, full mode, from the packet. Changes since round 3: 90 min, the *Taitopolku* section, two numeric tasks and one explain task in inquiry.json, teacher.md plan. The ten Sovella tasks and their solutions are unchanged from the round 3 PASS and were re-read for consistency with the new text (s9, s10 match the "calculated column" and "pätevyysalue" the path teaches).
- Taitopolku: the chain table → calculated column → graph → analysis is staged, with a worked model (tangent 1,0 m/s, area 2,25 m, both cross-checked), a pysähdy check (12 N · 0,50 m = 6,0 J) and fading support: guided task, then a unit-conversion task, then a transfer to another module's context. I verified the numbers: s = 0,25 t² fits the table, the tangent through (1,0; 0) and (3,0; 2,00) gives 1,0 m/s, the area of v = 0,50 t gives 2,25 m; lift 1,5 m/s; spring work 0,48 J with the three mistake values 48, 0,54 and 0,72 each tied to a real slip; the exam-answer 36 m and 2,0 m/s² with four observable criteria and a model answer showing where the values are read.
- Workload fits: the lesson plan sums to 90 min (5+10+10+10+37+13+5), the extra 15 min of Taitopolku sit inside Sovella and the pool for skipping is named.
- Rubrics use shared criteria keys with task-specific details; solutions follow the seven steps, symbolic first; common mistakes and "Hyväksytään myös" are real. Finnish is clear.
- Phone usability and the new figures were not opened here (visual role). `docs/coverage/fy9-mittaaminen.md` is not in the packet, so coverage gaps were not judged.
- Hash at start and end: 41028175406a58f6.
