VERDICT: PASS
CONTENT-HASH: aca89470ffe02a4c

## Blocking

## Polish
- exercises.json:346 (fy4-4-L2-10, reason $F = mg$) — "about 26 times": 3.92·10^6 : 1.48·10^5 = 26.5 — "over 25" or "about 27" is more exact.
- solutions.md:203–205 and :216 ($(F, a)$ and $(1/m, a)$ tasks) — Kaava says "Kitkaa ei oteta huomioon", Periaate "Kitka on pieni" — state the assumption once in the same words.
- solutions.md:178 (hissi) — the paragraph opens "Väite nollasta kokonaisvoimasta …" without the context of the options (wording).
- solutions.md:103 — $a = |v - v_0|/\Delta t$ with "ylöspäin" stays outside the signed $\Sigma F = ma$ chain; correct, but $a = \Delta v/\Delta t$ would match the other steps.

## Checked
- Delta: only the Principle of fy4-4-L2-10 changed. The rest was not reviewed again. The earlier Polish item on this Principle is resolved.
- Recomputed: 4.0·10^5 kg · 22.2 m/s / 60 s = 1.48·10^5 N, 1.5 < 3 → 10^5 N = key and answers.py; 50…70 s gives 1.27…1.78·10^5 N, still 10^5.
- Wrong options under the rule: 148 N → 10^2, 1.48·10^4 N → 10^4, 5.33·10^5 N (5.3 > 3) → 10^6; exactly one is correct.
- The over-3 rule in the Principle agrees with "the factor 1.5 is below 3" in the closer calculation and in the correct option's feedback.
- answers.py runs. The hash was the same at the start and the end.
