VERDICT: FAIL
CONTENT-HASH: d65544249047ee3d

## Blocking
1. **A, fy7-s2 c).** The smallest speed is a "vähintään" limit, and the guardrails round such a value up. The exact value is 11,42 km/h. At 11 km/h the dynamo gives 5,8 V, so the task's own condition (at least 6,0 V) is not met. The fi source has the same answer.
   - solutions.md, NYT: "$v_\text{min} \approx 3{,}2\,\text{m/s} \approx 11\,\text{km/h}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa."
     UUSI: "$v_\text{min} \approx 3{,}2\,\text{m/s} \approx 12\,\text{km/h}$. Vastauksessa on kaksi merkitsevää numeroa, kuten lähtötiedoissa. Pienin vauhti pyöristetään ylöspäin, jotta jännite varmasti riittää."
   - tasks.json, s2 c, units_precision detail, NYT: "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 11\\,\\text{km/h}$"
     UUSI: "$v_\\text{min} \\approx 3{,}2\\,\\text{m/s} \\approx 12\\,\\text{km/h}$"
   - tasks.json, s2 c, answer tolerance: 0.03 -> 0.06, so that 12 km/h is inside it. The accepted range 11–12 km/h in "Hyväksytään myös" can stay.

## Polish
- s1 d) Järkevyys: the slit size is not given. NYT "Ero on paljon suurempi kuin raon koko, joten magneetti erottaa isotoopit varmasti." -> UUSI "Ero on useita senttimetrejä, joten kapea rako erottaa isotoopit."

## Checked
Read in full: tasks.json, solutions.md, figures.json, figures.py, answers.py. Looked at all 6 rendered figures. The force diagram in s1 a is right: v right, B into the page, F_m up, F_s down and equally long, upper plate positive, velocity not drawn as a force.

Computed with my own script:
- s1 b–e: 7,25e5 m/s, 2900 V, 0,2069 T, 7,24 cm, mass ratio 0,91, 7,60e5 m/s.
- s2 a–c, e: 33,3 Hz, 9,90 V, 18,8 km/h, 11,42 km/h, 0,955 N, 1 % hill 8,8 N.
- s3 a–e: 9,40 ohm, 846 kW, 28,0 kW, 17,18 kV, 7,6 cm, 20 t and 613 t, 0,012 and 8,53 N/m, weight 3,97 N/m.
- s4 a, c, d, e: 1449 K, 80,44°, 13,84°, ±36 K, 362 nm; the Planck curve peaks at 2,0 µm and rises across the visible band (b).
- s5 a–d: six sines, slope 6,00e-4 1/nm, 600 lines/mm, 589 nm, ±2,7 nm, helium and sodium angles in orders 1 and 2.

All agree. Judged by reading: s1 a, s2 d, s4 b, s5 e. Criteria sums match the points (16, 16, 17, 17, 17). Scope is FY7. Invented and simulated data are marked.
Not checked: the cited sources (AME2020, IUPAC, NIST) against the originals. The fi source was read only for s2 b and c.
