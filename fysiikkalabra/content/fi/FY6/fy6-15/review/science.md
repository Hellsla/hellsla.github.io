VERDICT: PASS
CONTENT-HASH: 0cea0a63d8dfe588

## Blocking

## Polish
- inquiry.json, keittio solution — "kaksi merkitsevää numeroa kuten tehossa 1200 W": by the guardrails trailing zeros are significant. Say that the table's powers are typical values, or give 13,9 A as the feedback and conclusion do.
- exit-ticket.json, answer 1 — "päästää läpi jopa 16 A:n virran": the lesson says a fuse can carry a small overcurrent for long. "Pitkäaikaisesti vähintään 16 A:n" would agree with it.
- lesson.md, figure vikavirtasuoja — the source has no earth symbol, so the return path of I_v from the ground is not visible. An earth symbol at N by the source would close the loop.

## Checked
- Recomputed in one script: 8,70 A; 13,9 A; 22,6 A; 12,6 A; 19,6 A; 7,8 A; 230 mA; 1,15 and 11,5 mA; 131 W; 2,56. The mistake values 8,87, 45,4 and 88 167 are right. All match lesson-answers.py.
- P = UI for alternating current carries its condition (in phase, or power factor about one).
- Fuse, protective earth and RCD: the mechanisms are right, the TN system is named, and the RCD's limit (touching L and N) is stated.
- Pictures checked: parallel group with the fuse in the common line; fault current through the person or up the PE conductor; both L and N through the RCD's ring, I_L − I_N = I_v; class symbols I, II and III.
- Effects scale: 0,5, 10, 30 and 50 mA sit correctly on the logarithmic axis. The thresholds and the 1 s condition fit IEC 60479-1.
- Class III limits 50 V AC and 120 V DC, and air's 3 MV/m, are right.
- Step voltage, the bird on the line and the shoe conditions are causally right.
- Each choice has exactly one correct option, and the distractors' feedback is right.
- Theory, summary, model answers and exit ticket agree; safety statements are cautious.
- Hash the same at the start and at the end.
