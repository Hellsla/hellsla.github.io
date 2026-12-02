VERDICT: PASS
CONTENT-HASH: c3d73802b5798866

## Blocking

## Polish
- solutions.md:84 (L2-01, Järkevyys) — The unit symbol $\text{r/min}$ appears only here; the task and Annettu say "kierrosta minuutissa". — Write "$1200$ kierrosta minuutissa" or introduce the symbol once, to match the task text.
- solutions.md:132 (deviation, Kaava) — $\cdot 100\,\%$ still starts its own row after the fraction (carried). — One row would match the substitution row.

## Checked
- Delta: the only change adds a unit to the rotation rate $1200$ in L2-01's reasonableness check. The physics is unchanged.
- Recomputed L2-01: $A = 0{,}060\,\text{m}\cdot 0{,}080\,\text{m} = 0{,}0048\,\text{m}^2$, $f = 1200 : 60\,\text{s} = 20\,\text{Hz}$, $e_0 = NBA\cdot 2\pi f = 22{,}6\,\text{V} \to 23\,\text{V}$ (2 s.f., limited by the coil sides and $B$). This agrees with answers.py.
- Rounded check: $0{,}19\,\text{Wb}\cdot 125\,\text{s}^{-1}\approx 23\,\text{V}$. The factor in "used as hertz" is right: $1200 : 20 = 60$.
- Hash identical at start and end.
