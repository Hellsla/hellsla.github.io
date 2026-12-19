VERDICT: PASS
CONTENT-HASH: ad7ac269f57b13c7

## Blocking

## Polish
- inquiry.json:20 (hook `question`): the hook text does not mention the thermal camera, but the question asks what it sees. The Why line gives the context. — Optionally add half a sentence on the thermal camera to the hook.
- exit-ticket.json:4: "because $c = f\lambda$ is the same for all" says the equation is what stays the same, but it is the speed $c$. — Write "because $c$ is the same for all and $c = f\lambda$".

## Checked
- I recomputed every number in one script with my own formulas. The English text agrees: 3.0 m; 12 cm; 4.3 and 7.5 · 10¹⁴ Hz; 9.7, 9.4, 3.6 and 1.0 µm; 502 nm; 5773 K; 2.47 vs 3.22 µm; 2.61 m; 1072 nm (mistakes 1193 and 1.072); 1106.85 °C (mistakes 1380 and 1653.15). These also agree with lesson-answers.py.
- Model values: peaks at 966, 644, 483 and 9659 nm, with λ_max T = 2.898 · 10⁶ nm·K. The visible share at 300 K is 10⁻²¹ %, so "less than 0.01 %" is correct.
- The inquiry matches the Finnish version by script: the same correct options, answers, tolerances, mistakes, initial states, locked `alue` and measured `lmax`. Exactly one option is correct in each item, and the feedback is right.
- The figure SVG is identical to the Finnish figures, which I checked at the pixel level: "curves" is to scale with peaks at 483, 580 and 724 nm, and the spectrum boundaries are right. The English alt texts carry the same numbers.
- The sim.js change is drawing only. The English captures show a decimal point and the right readouts: at 5800 K, 500 nm and 43.9 % (my values 499.6 nm and 43.9 %); at 3000 K, 966 nm.
- Physics and scope are the same as in the Finnish version: radiation is presented as the classical model, Wien's law is approximate for real bodies, kelvins are required, and Stefan–Boltzmann appears only qualitatively.
- The worked example solves symbolically first, gives three significant figures and checks the result against the IAU value. The model answers and the exit ticket agree with the theory.
- The hash was the same at the start and at the end.
