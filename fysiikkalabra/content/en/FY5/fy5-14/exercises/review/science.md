VERDICT: PASS
CONTENT-HASH: 5479add3843adb41
Mode: delta (L2-07: the student's formula symbol changed from v_L to v_H)
Round 1

## Blocking
(none)

## Polish
- content/en/FY5/fy5-14/exercises/solutions.md:187 — The Principle names the wrong formula but not the substitution behind it. The student put the car's speed $30.0\,\text{m/s}$ in place of $v_\text{H}$, but the listener's speed is $0$ — Optional: add one clause saying so.

## Checked
- L2-07 task text: $f = f_0 (v + v_\text{H})/v$ is exactly the chapter's moving-listener formula, with the symbol that L2-03 (solutions.md:88–91) uses for the listener's speed. The student's error is now unambiguous: he used the moving-listener formula for a moving source. The old $v_\text{L}$ made the formula a malformed source formula, and the new version removes that.
- The student's value follows from his formula: $500 \cdot 370/340 = 544.1\,\text{Hz}$ → $544\,\text{Hz}$, as the task states.
- Correct value, recomputed: $f = f_0 v/(v - v_\text{L}) = 500 \cdot 340/310 = 548.4\,\text{Hz}$ → $548\,\text{Hz}$. This matches answers.py and exercises.json `answer` 548 (tolerance 0.2 % covers rounding).
- The solution uses $v_\text{L}$ for the source (the car), in line with the chapter's notation. The sign is right for approach, and the reasonableness check (a rise of 48 Hz against an estimate of 44 Hz) holds.
- The change is confined to the one diff line: no other symbol, number or unit moved.
- The hash is the same at the start and the end.
