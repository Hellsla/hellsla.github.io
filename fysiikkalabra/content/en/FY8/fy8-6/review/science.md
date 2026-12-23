VERDICT: PASS
CONTENT-HASH: 565f5925b05dbbe2

## Blocking

## Polish
- exit-ticket.json:3 — for a laser diode, "threshold" usually means the lasing threshold current — say "the voltage at which it starts to conduct", or use a violet LED (carried over from round 1, not part of this delta).
- inquiry.json:306 (virhe, correct feedback) — "about 0.1 V lower for every LED": the data's differences are 0.06–0.12 V — "0.06–0.12 V lower", "the slope stays close to h/e" (carried over).
- inquiry.json simulaatio `model` — "as in real LEDs" is unconditional — "as in many real LEDs" (carried over).

## Checked
- Delta: lesson-answers.py `exit-1` now computes hc/(e·405 nm), so it matches the exit ticket question (violet 405 nm), not 470 nm as before. This fixes my round-1 polish item.
- Recomputed with CODATA constants: 3.0613 V. lesson-answers.py prints 3.0617 V because it uses the rounded constants (h = 6.626e-34, e = 1.602e-19). Both round to 3.06 V, which is the exit-ticket answer, and the gap is far below the rounding.
- The comment on the changed line is right ("hc/(e λ) ≈ 3,06 V"). The exit-ticket solution is symbolic first and uses the right units (J·m divided by C·m gives V). Its claim that a measured threshold is a little lower agrees with the theory.
- Nothing else changed, and the delta touches no other answer key or task. The content hash was 565f5925b05dbbe2 at the start and at the end.
