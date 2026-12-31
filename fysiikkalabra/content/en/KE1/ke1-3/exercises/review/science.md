VERDICT: PASS
CONTENT-HASH: 3e4184c7e8652f25

## Blocking

## Polish
- exercises.json:439 (L3-04, "hydrogen and helium") — "The other helium lines" refers to the yellow line, which is named only at the end of the sentence. — "The helium lines other than the yellow one (for example …) do not appear". Same in the Finnish.
- exercises.json:39 (L1-03) — "Count the protons in the nucleus in the picture", but the picture gives the number 13 p⁺ and draws no protons. — "Read the number of protons …" (from the previous round, not in this change).
- exercises.json:392 (L3-01, answer) — "fine structure" is a spectroscopy term for the small splitting of lines. — "the exact structure of the energy levels" (previous round, not in this change).
- exercises.json:415 (L3-03) — atomic mass 10.81 has no unit. — $10.81\,\text{u}$ (previous round, not in this change).
- solutions.md:35 (L1-05) — N_outer is not named. — "where N_outer is the number of outer electrons and N_M …" (previous round, not in this change).

## Checked
- Delta: only the L3-04 feedback (exercises.json:439) and model answer (solutions.md) changed; the other tasks were not reviewed again.
- The change is right: the 589 nm line of X is close to helium's 588 nm, so only the other helium lines, 447, 502 and 668 nm, are clearly missing. The removed "No helium lines appear" was less exact.
- The reasoning holds: a mixture shows the lines of all its substances (Principle), so the missing lines rule helium out.
- Line sets compared by script with the values in the figure code: H + Na = X; H + He and He + Na are not X.
- Hydrogen lines computed from the Rydberg formula in air: 410.2, 434.1, 486.1 and 656.3 nm; same as the figure when rounded.
- L3-04 has exactly one correct option, equal to `answer`; the feedback of the three wrong options is right and agrees with the solution.
- The changed sentences say the same as the Finnish, with the same numbers.
