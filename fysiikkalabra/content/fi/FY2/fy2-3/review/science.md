VERDICT: FAIL
CONTENT-HASH: ed96b58821a8411a

## Blocking
- content/fi/FY2/fy2-3/inquiry.json:458 — A (unit error): "Jaoit tunteina annetun energian minuuteilla" says the energy is given in hours. Hours are a unit of time; the energy is in watt-hours, as the same sentence shows (1200 Wh). The lesson teaches exactly this distinction, and answer 13 now shows the sentence too — "Jaoit wattitunteina annetun energian minuuteilla" (en and fi-easy already say watt-hours).

## Polish
- inquiry.json:81 — the box says all the powers are values "from the chapter's table", but the table has no toaster and its lamp is 8 W, not 10 W — "Laitteiden tehot ovat tyypillisiä pyöristettyjä arvoja, eivät minkään tietyn laitteen mittauksia".

## Checked
- Full lesson part read: lesson.md, inquiry.json, exit ticket, sim-spec, sim.js, lesson-answers.py.
- Value 13.2: 1200 Wh : 90 min = 13.33. The match runs in templates/inquiry.js:491 (2 % of the value, so 12.94–13.46), not in virhe.js, which only gives the general hint.
- On the built page 13, 13.2, 13.3 and 13.33 get this feedback; 12.9, 13.5, 0.8, 0.013, 1200, 13000, 48000 and 72000 do not; 790, 800 and 816 are accepted.
- On the built page the other mistake values (0.8; 21900, 0.91; 900, 54000, 5; 0.5, 1800) get their own feedback.
- Every number of the text, example, options, solutions and exit ticket recomputed in one script: all agree.
- Exactly one correct option in each choice item; distractors are wrong and their physics is right, apart from the Blocking item in a numeric feedback.
- Experiments isolate the varied time; E_A = 540 kJ = E_B at 900 min, 1 kWh at 30 min.
- Sim: E = Pt, slope = power, steady-power limit stated. test_sims.py passes for fi, en and fi-easy; test_inquiry.py (Finnish page) 114 passed.
- Figures: bar lengths, line slopes and rectangle areas are to scale (from coordinates; no captures existed).
- Scope: no work, force or efficiency. Hash the same at the start and the end.
