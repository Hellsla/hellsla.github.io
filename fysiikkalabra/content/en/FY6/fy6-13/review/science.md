VERDICT: PASS
CONTENT-HASH: 6d6755e549ea318c

## Blocking

## Polish
- lesson.md:237 — "about 2 W" has one significant figure, but the reasonableness check gives "≈ 3.4 s". This line is an estimate and was already noted in my previous report. — "≈ 3 s" would match the data better.

## Checked
- In inquiry.json, the retrieval feedback now writes energy as W = Pt instead of E = Pt. This matches the lesson's energy symbol (W = ½QU = ½CU², glossary) and avoids a clash with the field strength E = U/d used in the same lesson. I recomputed 4000 W · 0.0010 s = 4.0 J. The two distractor feedbacks (kJ: time not converted; mJ: power not converted) are still correct, and exactly one option is correct.
- lesson.md:29: "Charging is practically complete when U_C is almost equal to U_0; hardly any current passes" is physically more accurate than the old "ends … no more current". The real approach is asymptotic, and this wording says so without the exponential function, so it stays inside the scope (charging only qualitatively). It matches the Finnish lesson (line 29).
- lesson.md:237: "If about 2 W is transferred to the capacitor" names the power actually delivered to the capacitor, not the batteries' output, which is a more accurate energy-flow claim. I recomputed it: W = ½ · 150 µF · (300 V)² = 6.75 J, Q = CU = 0.045 C, ½QU = 6.75 J, and 6.75 J : 2 W = 3.375 s ≈ 3.4 s. The ratio to the 1.0 ms flash is about 3400, so "over three thousand times" holds. It matches the Finnish line 239.
- The diff changes no formula, model condition or answer value. The rest of the lesson is as I passed it.
- The content hash (--lang en) is 6d6755e549ea318c at the start and at the end.
