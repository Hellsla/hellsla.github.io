VERDICT: DONE

Changed in fi, en and fi-easy (identical numbers):
- lessons/FY8/fy8-13/answers.py: L2-02 = 4,1 h, L3-05 = 2,3 h, L3-04 = 58 Bq/m³ (floor, "at most" values rounded down).
- exercises.json: answers L2-02 4,1 h, L3-05 2,3 h, L3-04 58 (tolerances kept 0,02 / 0,04 / 0,02: they accept both the safe-side value and the exact one, not the rounded-up one); L1-06 feedback "keskimääräistä pitkän aikavälin terveysriskiä" (en: "average long-term health risk").
- solutions.md: L2-02 and L3-05 Vastaus says the exact result (4,1667 h; 2,357 h) is rounded down because the limit is a maximum, with the rounded-up dose (100,8; 25,5 µSv) named; reasonableness checks now 4,1 h · 24 = 98,4 µSv ≤ 100 µSv and 2,3 h · 10,6 = 24,4 µSv ≤ 25 µSv. L3-04 d) 58,75 rounded down to 58. L1-06 Periaate gains the same "average long-term" wording.
lint, check_solutions and check_i18n are clean (warnings only: solution lengths, unchanged kind).
