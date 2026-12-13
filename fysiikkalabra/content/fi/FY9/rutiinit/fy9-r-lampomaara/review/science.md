VERDICT: PASS
CONTENT-HASH: 604ed80b7c7d5a49

## Blocking
None.

## Polish
- Aluminium 897 J/(kg·K) (CRC) vs 896/900 elsewhere: a small difference (P9), not a contradiction.

## Checked
- Round 2 delta. The earlier science polish was fixed in fi, en and fi-easy: lampomaara-m Järkevyys now says only "alle kilogramma vettä" (max 976 g), and `kylpy` is "Pesuvettä pesuvadissa" / "water in a wash basin" (100–500 g, 4.27–83.8 kJ, fits). The step-7 bound now carries units: c kJ/(kg·K) · 1 kg · ΔT K gives kJ, which is dimensionally right.
- Changed range `kahvi` Q 30–100 kJ, ΔT 40–60 K: m = Q/(cΔT) = 120–594 g (my recomputation), a plausible coffee-maker fill. The earlier 32 g low end is gone.
- Regenerated packet: I recomputed all 1200 rows with my own formulas (answers rounded half up to sn, every error value): 0 mismatches, and no error value within 5 % of its answer. Per-context ranges are realistic (kattila 298–976 g, pesu 180–976 g, metals ΔT 3.89–150 K).
- en "have" grammar and the fi-easy heading are fixed. No new physics claims.
