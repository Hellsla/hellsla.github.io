VERDICT: PASS
CONTENT-HASH: b5b98399966a24b9

## Blocking

## Polish
- `exercises/solutions.md:116` (L3-01, Sijoitus) — still writes 42 dB and 80 dB where the data are now 42,0 dB and 80,0 dB, and $I_K$ as 1,0 · 10⁻⁴ W/m² beside $I_H$ = 1,90 · 10⁻⁴ W/m² — write 42,0, 80,0 and 1,00.

## Checked
- Delta: only the L3-01 text (42,0 dB, 80,0 dB, answer to one decimal) and the Annettu line changed; the rest of the set was not reviewed again.
- L3-01 recomputed: shouts 82,79 dB, all sources 84,63 dB, rise 4,63 dB; key, solution and answers.py agree.
- One decimal fits data given to 0,1 dB; the window 4,54–4,72 dB accepts 4,6 and rejects 5,8, 3,0 and 2,8 (the usual mistakes).
- The simpler wording keeps every assumption: equal intensities, independent sources, the announcement already on when the shouting starts.
- Hash the same at the start and the end.
