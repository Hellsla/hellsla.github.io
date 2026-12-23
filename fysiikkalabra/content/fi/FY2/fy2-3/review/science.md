VERDICT: PASS
CONTENT-HASH: 1dd10c3ca05d1a08

## Blocking
None.

## Polish
None.

## Checked
- Re-review of the B 905 fix (diff read): inquiry.json:458 now says "wattitunteina annetun energian", the right unit for 1200 Wh, and inquiry.json:81 no longer says the sim's powers come from the chapter's table; its seven powers match sim.js. Nothing else changed since the previous report (that review was of the full lesson; its checks below still hold and were not rerun).
- Full lesson part read: lesson.md, inquiry.json, exit ticket, sim-spec, sim.js, lesson-answers.py.
- Value 13.2: 1200 Wh : 90 min = 13.33. The match runs in templates/inquiry.js:491 (2 % of the value, so 12.94–13.46), not in virhe.js, which only gives the general hint.
- On the built page 13, 13.2, 13.3 and 13.33 get this feedback; 12.9, 13.5, 0.8, 0.013, 1200, 13000, 48000 and 72000 do not; 790, 800 and 816 are accepted.
- On the built page the other mistake values (0.8; 21900, 0.91; 900, 54000, 5; 0.5, 1800) get their own feedback.
- Every number of the text, example, options, solutions and exit ticket recomputed in one script: all agree.
- Exactly one correct option in each choice item; distractors are wrong and their physics is right.
- Experiments isolate the varied time; E_A = 540 kJ = E_B at 900 min, 1 kWh at 30 min.
- Sim: E = Pt, slope = power, steady-power limit stated. test_sims.py passes for fi, en and fi-easy; test_inquiry.py (Finnish page) 114 passed.
- Figures: bar lengths, line slopes and rectangle areas are to scale (from coordinates; no captures existed).
- Scope: no work, force or efficiency.
- Hash 1dd10c3ca05d1a08 at the start and at the end of the re-review.
