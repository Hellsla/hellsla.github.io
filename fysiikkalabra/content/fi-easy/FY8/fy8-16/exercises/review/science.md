VERDICT: FAIL
CONTENT-HASH: 9534450380888b34

## Blocking
- content/fi-easy/FY8/fy8-16/exercises/solutions.md:253 (L3-02 Vastaus) — A: the rounding reason is wrong. "Kolme merkitsevää numeroa, koska muuntoluku 931,5 on pyöristetty arvo": 931,5 has four significant figures, and so has 0,007809 u, so the data allow four (7,274 MeV; the more exact 931,494 also gives 7,274). It also contradicts fy8-10 (L1–L2) and fy8-11, where 931,5 is the reason for four figures. — Restore 7,274 MeV: "neljä merkitsevää numeroa, koska massojen erotuksessa 0,007809 u ja muuntoluvussa 931,5 on neljä", with `answer` 7.274 in exercises.json.

## Polish

## Checked
- L3-02 recomputed: Δm = 0,007809 u, Q = 7,2741 MeV, 0,606 MeV per nucleon; 7,68 − 7,07 = 0,61 MeV. The physics and the number 7,27 are right; only the reason is wrong. The 2 % tolerance accepts 7,27 and 7,274.
- The figures.json description keeps the same content (32 nuclei, peak about 8,8 MeV, Fe-56).
- Hash the same at the start and at the end.
