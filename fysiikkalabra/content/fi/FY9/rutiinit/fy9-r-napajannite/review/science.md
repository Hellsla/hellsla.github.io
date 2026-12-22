VERDICT: PASS
CONTENT-HASH: eba7faa85de6f3d5

## Blocking
None.

## Polish
- en, `ratkaisu` step 3 (Formula): Finnish words are left in the English text: "joten" (nj-virta, nj-jannite) and "ja" (nj-jannite); replace with "so" and "and".
- en: the situation says "electromotive force", the solution and feedback "source voltage"; use one term.
- nj-virta-tunnettu, `akku`: 0.0500 Ω with 150 A gives terminal voltages down to 4.88 V (23 of 150 rows under 9 V), a nearly dead battery rather than a normal start. rs 0.0100–0.0250 keeps every row at 8.2 V or more; the test 12.0 V, 0.0500 Ω, 150 A then moves too.

## Checked
- All 12 hand-computed tests and all 900 table rows (answers and both error values per row) recomputed from the task data in SI units with my own formulas: 0 differences.
- Each error formula compared with its feedback in fi, en and fi-easy: the described mistake produces the value.
- Principle, formula, conversions, substitution and check line read in fi, en and fi-easy; all mathematics is identical in the three languages.
- U = E − R_s·I, I = E/(R + R_s) and U = ER/(R + R_s) follow from the voltage law named in the principle.
- Constant lamp resistance is stated. Terminal voltage is below the source voltage on every row.
- Figure: internal resistance inside the battery, terminals and current direction correct.
