VERDICT: FAIL
CONTENT-HASH: 300051ed1a924124

## Blocking
- solutions.md:326 (L3-04) — A: "Pulkka lähtee liukumaan, koska tan 14,0° = 0,249 > μ₁" (new in this diff). μ₁ = 0.060 is the sliding friction coefficient (the solution's own force is liukukitka); whether a sled at rest starts to slide depends on the static coefficient, which the task does not give. The same set says so at solutions.md:299 (L2-07: the angle at which a body at rest starts to slide "riippuisi lepokitkasta"). — Fix: "Liukuva pulkka kiihtyy rinteessä alas, koska tan 14,0° = 0,249 > μ₁."

## Polish
- solutions.md:345 (L3-05) — two figures "kuten nopeudessa 7,9 m/s", but that speed hardly matters: ±0.05 m/s changes F_v by about 0.6 N. 2,2 kN is a fair answer — give the real reason: the distance is estimated from mean speeds over 0.5 s intervals.
- solutions.md:274 (L2-05) — a is now 0,40 m/s² (two figures), and N keeps three "kuten massassa" — add that g + a = 10,21 m/s² is known to two decimals.
- solutions.md:323 (L3-04) — (carried) typo "yksikköttömiä".

## Checked
- Mode: delta. Judged: L2-02, L2-05, L2-08, L3-04 and L3-05 where the diff touches them. The rest was not reviewed again.
- L2-02 recomputed: 36.713 − 13.005 = 23.708; 23.708/172.72 = 0.1373. The added decimals now add up.
- L2-05 recomputed: a = 0.40 m/s², N = 633.0 N.
- L2-08: "Mitä" changes no physics; still one supported conclusion.
- L3-04 recomputed: L = 16.33 m, v = 7.67 m/s, tan 14.0° = 0.249; the numbers are right, only the reason for starting is wrong.
- L3-05 recomputed: h = 55.625 m, F_v = 2205 N, c) 851 N. The answer 2.2 kN is inside the 2 % tolerance.
- Hash the same at the start and the end.
