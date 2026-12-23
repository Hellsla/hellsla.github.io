VERDICT: FAIL
CONTENT-HASH: 4b2a6d16fd96a5dd

## Blocking
- tasks.json:545, 548, 553 and solutions.md:298, 300 (fy6-s4 d) — **B**. The criteria and the solution say the capacitor "on edelleen 300 V:ssa" and require 300 V : 1,0 kΩ = 0,30 A. The task never says that the capacitor is fully charged when the battery is removed. Its own stem says the voltage is 220 V after a flash, so a student may correctly use 220 V (0,22 A) and lose the point. Fix the task text, for example: "Salamalaitteen kondensaattori on ladattu jännitteeseen 300 V, eikä salamaa ole vielä käytetty. Korjaaja irrottaa laitteesta pariston ja avaa laitteen heti sen jälkeen."

## Polish
- solutions.md:196 (fy6-s2 d, Järkevyys) — "Jos sulaketta ei olisi, kaapeliin siirtyisi … 15 W" suggests that the fuse prevents this, but the answer says the fuse may not blow for a long time. Better: "Niin kauan kuin sulake ei pala, kaapeliin siirtyy …".
- fy6-s2 d — answer "toimiiko suojaus" directly: the fuse may carry 4,3 A for a long time, so it does not reliably keep the cable under 4,0 A.
- fy6-s3 `source_note` — say that the 5,0 m/s in part c is also made up for the task; the text calls it a measurement.

## Checked
- The three Blocking items of the previous report (s1 d criterion, s1 c "lähes seitsemän kertaa", s3 a air resistance) are fixed correctly in the Finnish files. The en and fi-easy versions were not checked.
- All numbers recomputed with my own script; they agree with the solutions and answers.py.
- s1: fit −1,194 V/A and 4,598 V, largest deviation 0,02 V; 2,0 W; 13 %; drift at most 0,06 Ω; drift speed 0,073 mm/s.
- s2: 2,5 A; 16,7 W; 18,7 W; cable 5,0 → 2,5 W; 4,29 A; 8,6 V; 15 W.
- s3: 1,8·10⁻⁷ N; 13,4 m/s; 14 %; 3,2·10⁻⁹ N. Estimated drag at 5 m/s is about 2·10⁻⁷ N, so 5,0 m/s is realistic.
- s4: 14,85 J; 6,86 J (46,2 %); 26,4 A; 6,9 kW; 0,30 A at 300 V.
- Points add up in every part (15, 15, 16, 14). Scope stays inside FY6; other correct methods are accepted.
- The four figures, viewed in the preview: meters, polarity, current and field directions, and graph points are right.
- Hash the same at the start and at the end.
