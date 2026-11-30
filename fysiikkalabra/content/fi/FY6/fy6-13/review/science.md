VERDICT: PASS
CONTENT-HASH: 3475dab96fa14cf3

## Blocking

## Polish
- inquiry.json:574,576 — (carried from round 1, not changed) The tarkistus-3 model answer and its criterion say the charge and voltage "säilyvät", with no limit. Real capacitors leak, and the theory says "pitkään". — Write "säilyvät pitkään" so the answer matches the theory.
- lessons/FY6/fy6-13/lesson-answers.py:68,81-83 — (carried from round 1, not changed) `air-1cm-kV` and the old `kertaus` E = U/d entries match no number on the page. — Remove them.

## Checked
- Delta: lesson.md:235 now gives W ≈ 6,75 J (three significant figures, from 150 µF and 300 V) and P ≈ 6,8 kW (two, limited by 1,0 ms). The round-1 polish item is fixed. The sentence after it says where each figure count comes from.
- Recomputed: W = ½·150·10⁻⁶ F·(300 V)² = 6,75 J, P = 6,75 J : 1,0·10⁻³ s = 6750 W ≈ 6,8 kW. These match the Sijoitus chain (lines 222-231), the Järkevyys check (Q = 0,045 C, 6,75 J, ≈ 3,4 s) and lesson-answers.py ex-W/ex-P.
- The en and fi-easy Tulos sentences give the same numbers and figure counts.
- Hash the same at start and end.
