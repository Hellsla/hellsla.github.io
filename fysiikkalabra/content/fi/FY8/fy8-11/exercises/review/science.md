VERDICT: PASS
CONTENT-HASH: f8c242a147aeb278

## Blocking
(none)

## Polish
- exercises/solutions.md:143 (L2-01) — "kolme merkitsevää numeroa kuten ajassa 365 d": a time span the task sets is exact by the guardrail, so it is not strictly the limiting datum. 1.51 kg is right to three figures; "three figures are enough" would be a better reason.
- lessons/FY8/fy8-11/answers.py — two stale comments: L3-01 "4,53 kg -> 4,5 kg" (the answer is now 4,53) and L3-02 "8,95e37" (the value is 8,94e37).

## Checked
- Read the whole delta packet (diff, exercise brief, guardrails), answers.py from line 22 (L2-03) on, and the changed tasks and L3-06 solution in the current files; unchanged tasks were not re-read, they were read for the previous report.
- Previous blocking items, all fixed: L2-08 feedback and solution now say separate nucleons; L1-08 rounding refers to 200 MeV; L2-01 is 1.51 kg and L3-01 4.53 kg in both the solution and exercises.json.
- Searched the set for the old wordings and the old values 1.5 kg and 4.5 kg: none left.
- Recomputed with own formulas: L2-01 1.5087 kg, L3-01 4.5257 kg, L1-08 3.204e-11 J, L3-02 8.944e37 1/s, L3-03 2.402e5 a, L3-06 49.83 h.
- Mistake values: 9000 = 1000·0.90·10, 387.4 = 1000·0.90^9, 1.746e-5 kg = time left in days, 241 = ten halvings in thousands of years; each feedback fits.
- answers.py run: every stored numeric answer agrees within its tolerance; the numeric answers are the same in the three languages.
- L3-06 new setting (laboratory sample, 5 h half-life) is realistic and agrees with its solution.
- L2-09 figure description now gives readings at A = 60, 100, 150, 200 and 240 (Finnish generator read; figure not re-rendered).
- Hash the same at start and end.
