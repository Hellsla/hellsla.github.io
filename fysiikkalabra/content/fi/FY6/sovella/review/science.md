VERDICT: FAIL
CONTENT-HASH: 9d6e592f7a151923

## Blocking
- tasks.json:132 (fy6-s1 d, criterion `uncertainty`) — **A**. "Ääriviivojen kulmakertoimet poikkeavat toisistaan … = 0,08 Ω, joten R_s = (1,20 ± 0,08) Ω". 2 · 0,02 V : 0,50 A is how far one extreme line differs from the *fitted* line; the two extreme lines differ from each other by 0,16 Ω. A difference of 0,08 Ω would give ±0,04 Ω. The solution is right. Fix: "Ääriviivan kulmakerroin poikkeaa sovitetun suoran kulmakertoimesta …".
- solutions.md:114 (fy6-s1 c, Järkevyys) — **A**. "yli seitsemän kertaa sisäistä resistanssia suurempi": 8,0 Ω : 1,2 Ω = 6,7. Fix: "lähes seitsemän kertaa niin suuri kuin sisäinen resistanssi". Fix the en and fi-easy versions too.
- tasks.json:330 and solutions.md:219 (fy6-s3 a) — **B**. The task asks which *other forces* act on the droplet and whether they are significant, but the solution and the criterion name only the weight. Air resistance also acts, and part c) says it grows to about the size of the electric force. Fix: add "Ilmanvastus on lähtöhetkellä nolla, mutta se kasvaa nopeuden kasvaessa ja voi tulla merkittäväksi (c-kohta)" to both.

## Polish
- solutions.md, fy6-s2 d — the task asks whether the protection works. State it directly: the fuse may carry 4,3 A for a long time, so the cable's 4,0 A limit can be exceeded, and the lamp must not be connected.

## Checked
- The change since the last pass (fy6-s2 d, fuse at 4,3 A) is right: 1,36 times the rated current need not blow a fuse for a long time. It agrees with fy6-15.
- s1 recomputed: fit −1,194 V/A and 4,598 V; largest deviation 0,02 V; 2,0 W; 13 %; drift 0,06 Ω; drift speed 0,073 mm/s.
- s2 recomputed: 2,5 A; 16,7 W; 18,7 W; 2,5 W; 4,29 A; 8,6 V; 15 W.
- s3 recomputed: 1,8·10⁻⁷ N; 13,4 m/s; 5,0·10⁻⁹ J (14 %); 3,2·10⁻⁹ N. Drag on a droplet of this mass at 5 m/s is about 2·10⁻⁷ N, so the measured speed is realistic.
- s4 recomputed: 14,85 J; 6,86 J (46,2 %); 26,4 A; 6,9 kW; 0,30 A.
- Points add up in every part (15, 15, 16, 14). Scope stays inside FY6, and other correct methods are accepted.
- The data are labelled as made for the task.
- Hash the same at the start and at the end.
