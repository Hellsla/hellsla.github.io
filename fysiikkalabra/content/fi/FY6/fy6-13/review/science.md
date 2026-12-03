VERDICT: PASS
CONTENT-HASH: 8f1ae415e2c492ed

## Blocking

## Polish
- content/fi/FY6/fy6-13/lesson.md:239 — The power now goes "kondensaattoriin", so the energy into the capacitor sets the time, 6,75 J : 2 W ≈ 3,4 s, exactly. "vähintään" no longer has a reason, unless 2 W is meant as an upper limit. — Write "noin" or "enintään noin 2 W". The en text (line 237) has the same issue.
- content/fi-easy/FY6/fy6-13/lesson.md:239 — The text still says "paristot antavat lataukseen noin 2 W", and fi and en now say the power goes to the capacitor. Both are correct physics: with a battery supply and losses, "vähintään" holds. But the versions now differ. — Make them say the same thing.
- inquiry.json:574,576 — (carried, not changed) The tarkistus-3 model answer says the charge and voltage "säilyvät" with no limit. The theory says "pitkään". — Write "säilyvät pitkään".
- lessons/FY6/fy6-13/lesson-answers.py:68,81-83 — (carried, not changed) `air-1cm-kV` and the old `kertaus` E = U/d entries match no number on the page. — Remove them.

## Checked
- Delta inquiry.json retrieval: the feedback now writes the energy as W = Pt. This matches the lesson's W for energy. Recomputed: 4000 W · 0,0010 s = 4,0 J. The correct option and both distractors' feedback are right. en and fi-easy are the same.
- Delta lesson.md:29: "Lataus on käytännössä valmis … lähes yhtä suuri … virtaa ei enää juuri kulje" is physically more accurate than "päättyy". The voltage approaches U_0 asymptotically, and the text stays qualitative (scope: no exponential). It agrees with figure 3, which shows U_C tending towards U_0, and with en and fi-easy.
- Recomputed: W = ½·150 µF·(300 V)² = 6,75 J; Q = 0,045 C; 6,75 J : 2 W = 3,375 s ≈ 3,4 s, about 3400 times 1,0 ms.
- Hash the same at the start and the end.
