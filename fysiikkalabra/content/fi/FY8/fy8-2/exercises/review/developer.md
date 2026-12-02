VERDICT: DONE

Changed in fi, en and fi-easy (same numbers):
- inquiry.json: ennuste-1 prompt now gives $E_n = -13{,}6\,\text{eV}/n^2$; ennuste-2 prompt gives the $n=1\to2$ gap $10{,}2\,\text{eV}$ and the visible range $1{,}7$–$3{,}3\,\text{eV}$. Correct options unchanged.
- exercises.json and solutions.md: fy8-2-L1-01 is now a one-step J to eV task ($4{,}50 \cdot 10^{-19}\,\text{J}$, answer 2,81 eV, complete solution). fy8-2-L3-02 is now a concept/reasoning task (why CO2 absorbs $15{,}0\,\mu\text{m}$ but not visible light) with a model answer and a Periaate/Mallivastaus/Järkevyys solution. Level 3 kept.
- lesson.md: the "Energiatilat selittävät viivat" paragraph is split into two in fi and en, after "tumma viiva"; no step removed. fi-easy was already split by the pysahdy block and is unchanged there. Line 14 now says "lähdettä viileämmän kaasun" (en: a gas that is cooler than the light source; fi-easy likewise).
- lessons/FY8/fy8-2/answers.py: L1-01 recomputed, L3-02 number removed.
- Not changed: the `spectra` figure has no such text label (only an aria-label), so figures.py is untouched.
lint, check_solutions and check_i18n are clean. The 6 lint warnings were already there.
