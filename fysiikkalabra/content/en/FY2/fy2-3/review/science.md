VERDICT: PASS
CONTENT-HASH: 0202ed8401d79896

## Blocking
None.

## Polish
- inquiry.json:81 — the box says all the powers are values "from the table in the chapter", but the table has no toaster and its lamp is 8 W, not 10 W — "The powers of the devices are typical rounded values, not measurements of any particular device".

## Checked
- Full lesson part read in this language; its numbers match the Finnish file item by item (inquiry.json, exit ticket).
- Value 13.2: 1200 Wh : 90 min = 13.33. The match runs in templates/inquiry.js:491 (2 % of the value, so 12.94–13.46), not in virhe.js, which only gives the general hint.
- On the built page 13, 13.2, 13.3 and 13.33 get this feedback; 12.9, 13.5, 0.8, 0.013, 1200, 13000, 48000 and 72000 do not; 790, 800 and 816 are accepted.
- On the built page the other mistake values (0.8; 21900, 0.91; 900, 54000, 5; 0.5, 1800) get their own feedback.
- Every number of the text, example, options, solutions and exit ticket recomputed in one script: all agree.
- Exactly one correct option in each choice item; distractors are wrong and their physics is right.
- Experiments isolate the varied time; E_A = 540 kJ = E_B at 900 min, 1 kWh at 30 min.
- Sim: E = Pt, slope = power, steady-power limit stated. test_sims.py passes for fi, en and fi-easy; test_inquiry.py (Finnish page) 114 passed.
- Figures: bar lengths, line slopes and rectangle areas are to scale (from coordinates; no captures existed).
- Scope: no work, force or efficiency. Hash the same at the start and the end.
