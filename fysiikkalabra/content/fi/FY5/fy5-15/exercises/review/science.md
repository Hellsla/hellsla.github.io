VERDICT: PASS
CONTENT-HASH: ec68c790e26f8da3

## Blocking

## Polish
- `exercises/solutions.md:116` (L3-01, Sijoitus) — the substitution still writes 42 dB and 80 dB where the data are now 42,0 dB and 80,0 dB, and $I_K$ is written 1,0 · 10⁻⁴ W/m² beside $I_H$ = 1,90 · 10⁻⁴ W/m² — write 42,0, 80,0 and 1,00.
- `exercises/solutions.md:117` (L3-01, Vastaus) — "yhden desimaalin tarkkuudella" could now give its reason: the levels are given to 0,1 dB.

## Checked
- Delta: only the L3-01 text (42,0 dB, 80,0 dB, answer to one decimal) and the Annettu line changed; the rest of the set was not reviewed again.
- L3-01 recomputed with my own formula: shouts 82,79 dB, all sources 84,63 dB, rise 4,63 dB; key, solution and answers.py agree.
- One decimal fits data given to 0,1 dB. The earlier polish remark on whole decibels is resolved: 5 dB no longer follows from the data or the instruction.
- Window 4,54–4,72 dB: 4,6 and 4,63 accepted; 5,8, 3,0 and 2,8 (the usual mistakes) rejected.
- The assumptions the solution needs (equal intensities, independent sources, the announcement on before and during) are in the task.
- Hash the same at the start and the end.
