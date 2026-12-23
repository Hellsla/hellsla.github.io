VERDICT: PASS
CONTENT-HASH: 253ef073495985be

## Blocking
None.

## Polish
None.

## Checked
- Checked now (B 915, B 918): the simulation again as a whole, and the git diff since the previous PASS (sim.js slider, three sim tests, English caption, "howto" in inquiry.json:80). Nothing else in the lesson changed.
- Model unchanged and right: E = P · t · 60 s, kWh = J : 3.6 · 10⁶, slope = power; "The slope is the power" is correct. Readouts on the page: 540 kJ at 5 min (1800 W), 540 kJ at 900 min (10 W), 1 kWh at 30 min (2000 W).
- Built Finnish page, emulated touch (Chromium) at 360 and 390 px and mouse at 1280 px: every quarter of an hour and the ends 1 and 1440 min can be reached on both sliders, so 900 and 30 min are too.
- All three pages: arrow keys step 1 min, also after a drag released outside the slider; "Set up" still gives 5, 10 and 60 min (5 and 10 cannot be dragged to, and need not be). The new howto states both step sizes correctly.
- Carried over from the earlier full review, not redone (the lines below); the test runs of the new version are as the coordinator reported them.
- Full lesson part read in this language; its numbers match the Finnish file item by item (inquiry.json, exit ticket).
- Value 13.2: 1200 Wh : 90 min = 13.33. The match runs in templates/inquiry.js:491 (2 % of the value, so 12.94–13.46), not in virhe.js, which only gives the general hint.
- On the built page 13, 13.2, 13.3 and 13.33 get this feedback; 12.9, 13.5, 0.8, 0.013, 1200, 13000, 48000 and 72000 do not; 790, 800 and 816 are accepted.
- Every number of the text, example, options, solutions and exit ticket recomputed in one script: all agree.
- Exactly one correct option in each choice item; distractors are wrong and their physics is right.
- Experiments isolate the varied time; E_A = 540 kJ = E_B at 900 min, 1 kWh at 30 min.
- Sim: E = Pt, slope = power, steady-power limit stated. test_sims.py passes for fi, en and fi-easy; test_inquiry.py (Finnish page) 114 passed.
- Figures: bar lengths, line slopes and rectangle areas are to scale (from coordinates; no captures existed).
- Scope: no work, force or efficiency.
- Hash at the end: 253ef073495985be. The howto (B 918) was committed during this review and was judged too.
