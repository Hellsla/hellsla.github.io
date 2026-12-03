VERDICT: PASS
CONTENT-HASH: 5aead1b0a6495138

## Blocking
- none

## Polish
- content/en/FY6/fy6-9/exercises/solutions.md (internal-energy task, Formula) — $U = R_\text{s} I$ reuses $U$, the terminal voltage in this chapter — write $U_\text{s} = R_\text{s} I$, as in fi (carried from the previous report).

## Checked
- Hash 5aead1b0a6495138 at start and end (`--exercises --lang en`).
- The diff changes only the `unit` of the car-battery vs. scooter-battery task from the Finnish "kertaa" to "times"; a dimensionless ratio, so the English unit word is right and the answer and tolerance are unchanged.
- Recomputed the answer: usable car-battery energy $12\,\text{V} \cdot 30\,\text{Ah} = 360\,\text{Wh}$, scooter $36\,\text{V} \cdot 7.8\,\text{Ah} = 280.8\,\text{Wh}$, ratio $1.282$; it matches the answer 1.28, and the tolerance 0.02 fits two-significant-figure data (7.8 Ah).
- No other "kertaa" unit is left in the English exercises.json.
