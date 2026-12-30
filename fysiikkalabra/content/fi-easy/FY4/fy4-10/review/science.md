VERDICT: PASS
CONTENT-HASH: 51475b17e2647ff4

## Blocking

## Polish
- lesson.md:12, Systeemi ja sen kokonaisliikemäärä (and inquiry.json:10): "vakiosuuruisen kokonaisvoiman impulssi" — constant magnitude alone does not give $\Sigma\overline{F}\,\Delta t$; the direction must be constant too — "vakion kokonaisvoiman impulssi", as the next section says ("voima on vakio").
- inquiry.json:388, `johtopaatos`, 4th criterion: it asks for the condition on external forces, which the prompt does not request — add to the prompt "Kerro myös, millä ehdolla liikemäärä säilyy."
- inquiry.json:140, `pred-3`, feedback of "Vain kevyempi…": "yhtä suuri kuin vaunun 2 työntö" can be read as a push by glider 2; the spring's push on glider 2 is meant — "Se työntää vaunua 1 yhtä suurella voimalla kuin vaunua 2, mutta vastakkaiseen suuntaan."
- lesson.md:69, pysähdy "Luistelija seisoo jäällä": the answer says the total momentum stays zero without the reason — add "Jään kitka on hyvin pieni."

## Checked
- Recomputed from the task texts with closed formulas: every lesson-answers.py value agrees except the soft bumper's (no closed form used; run in model.js, none quoted in the text).
- Worked example: 1.14 → 1.1 m/s; 38.25 → 32.49 kJ, 15 %. Kaava example 0.30 m/s, 0.072 → 0.036 J.
- Numeric tasks: boat 1.0 m/s, check 0.15 m/s; every listed mistake value (2.4, 0.706, 5.76; 0.60, 0.20) comes from the error its feedback names.
- model.js, 6246 runs over all masses, velocities and types: momentum constant to 1e-15, E_k + E_p + E_sis to 3e-6 J, elastic results within 5e-6 m/s of theory.
- Built page in the browser: exp-1, exp-2 and exp-3 values of u1, u2, pJ, EkJ at 0.20, 0.40, 0.60 kg match the feedback; only m2 varies.
- Simulation stopped mid-contact in all four types: F1 left, F2 right, equal lengths; p_kok unchanged; the temporary E_p is explained in the model box.
- Predictions and choices: exactly one right option each, distractors wrong for the stated reason; option figures' arrows match their texts (pred-2, pred-3).
- Figures: interaction pair on the right bodies, equal Δp arrows; tarra figure p equal, v halved; three event types consistent.
- Billiard derivation, conservation condition, Earth's recoil, explosion with more than two parts, summary and exit ticket agree; no two-dimensional collisions.
- Hash the same at the start and the end.
