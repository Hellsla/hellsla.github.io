VERDICT: DONE

Added one type-5 order-of-magnitude exercise, fy5-14-L1-11 (level 1, no reasons, not core): wavelength of a 2,0 kHz tone, v = 343,4 m/s (MAFY row, VERIFIED), answer 10^-1 m.
- content/{fi,en,fi-easy}/FY5/fy5-14/exercises/exercises.json: new task at the end of level1, same numbers in all three; wrong options carry computed errors (period as wavelength 10^-3, kilo as 10^4 -> 10^-2, kilo forgotten -> 10^2).
- solutions.md in the three languages: complete solution (Kysytty, Periaate, Mallivastaus with assumptions, symbols, conversion, estimate, calculation, answer, reasonableness).
- lessons/FY5/fy5-14/answers.py: mant/decade helpers and asserts R1 (mantissa 1,717 outside 2,5...3,5) and R2 (v 331...343,4 m/s all give 10^-1).
lint_lesson: 0 errors; check_solutions: ok.
