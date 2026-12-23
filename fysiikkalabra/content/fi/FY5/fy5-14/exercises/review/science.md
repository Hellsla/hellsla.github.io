VERDICT: FAIL
CONTENT-HASH: a65a9869d532399b

## Blocking
- exercises.json:404 (L3-02) — A: the check accepts at least ±2 % whatever `tolerance` says, so 436 Hz, the alternative the task must rule out, and even 440 Hz are answered "Oikein" (tried in the browser) — add `"exact": true` (444 is a whole number).
- exercises.json:217 (L2-01) — A: same cause: 262 Hz, the tuning fork's own frequency (no beats at all), gets "Oikein" — add `"exact": true`.
- exercises.json:386 (L2-09) — A: the box asks for the wavelength at 432 Hz (0,794 m), but the wavelength at 440 Hz (0,780 m, 1,8 % less) gets "Oikein", although part b) is about this very difference — ask in the box for the difference of the wavelengths in centimetres (answer 1,4, unit cm), and compute it in answers.py.
- solutions.md:9 (L1-01) — A: "Käsin käynnistetyssä ajanotossa reaktioaika voi silti muuttaa tulosta useita prosentteja": hand timing is uncertain by about 0,2 s (guardrails), which is 40 % of 0,505 s — "Käsin ajanotossa noin 0,2 s:n epävarmuus muuttaisi tulosta kymmeniä prosentteja, joten näin lyhyt aika mitataan sovelluksella." (numbers in LaTeX).

## Polish
- solutions.md:116 (L3-02) — a string at 436 Hz tightened past 440 Hz to 446 Hz would also give 6 Hz; uniqueness rests on "hieman" — add "Pieni kiristys ei riitä nostamaan taajuutta 436 Hz:stä 446 Hz:iin."
- exercises.json:202 (L1-11) — 0,17 m "eli kymmeniä senttimetrejä" — "eli noin 17 cm".
- exercises.json:259 (L2-05) — the key is 30,4, the solution's answer "noin 30 m/s" — use one precision.
- answers.py:39 — the old comment "lower fork 523 Hz -> higher 527 Hz" contradicts the task (519 Hz) — delete it.

## Checked
- Read: the whole exercise packet (exercises.json, solutions.md, answers.py, brief, figure code, guardrails) and CLAUDE.md; both task figures and one option figure seen rendered.
- Recomputed all 25 tasks from their texts: every key agrees (340,6; 7,556; 588; 352,75; 0,1667; 1400; 259; 3,70; 745,6; 23,07; 30,41; 262; 607,1; 519; 0,794; 27,82; 444; 0,4753; 254,8).
- Doppler tasks use the right formula and sign for source or listener; still air and speed of sound are given.
- Ultrasound: two shifts are right. L2-09: percentages, semitone share, 10¹² and prime sum are right.
- Closed-tube and mid-string node reasoning is right; the mid-plucked amplitudes follow 1/n².
- Figures: peaks every 200 Hz, loud moments every 0,25 s; the descriptions give the same data.
- Every choice has one correct option; feedback is right.
