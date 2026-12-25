VERDICT: PASS
CONTENT-HASH: 19d14574b5e7c743

## Blocking

## Polish
- lesson.md:12 — "raskaan kappaleen nopeuden muuttaminen vaatii suuremman voiman kuin kevyen" leaves the comparison implicit (same change in the same time); the next section corrects any wrong picture (C) — e.g. "yhtä suuri nopeuden muutos samassa ajassa vaatii raskaalta kappaleelta suuremman voiman".
- inquiry.json:104 — "liike-energia muuttuu puskurin pysyväksi muodonmuutokseksi ja sisäenergiaksi": a deformation is not a form of energy — e.g. "kuluu puskurin pysyvään muodonmuutokseen ja muuttuu sisäenergiaksi".

## Checked
- One script, own closed formulas against lesson-answers.py, 42 values, no difference: 6.0 m/s; 870 N, 0.57 N, ratio 1529, 145 N; 80 N; 12 m/s; ±120 and −4.0 kg·m/s. Mistake values checked by hand.
- model.js in node, 36 of the 72 settings (v₀ 0.5 and 2.0 m/s): I = Δp in each; the recorded curve's own area agrees within 0.05 %.
- Preview page in Playwright at 390 and 1280 px, five settings each: simState gives 0.0393 s/80.0 N, 0.157 s/20.0 N, I = −2.00 and −4.00 N·s, as the feedback and model answers say.
- New arrow scales: proportional within each width, v and p turn left after the bounce, F points left on the cart; the heaviest bounce (2 kg, 2 m/s) stays in the picture.
- The two new arrow-inside-picture tests read and sound; model tests run and pass (652).
- Experiments: one varied parameter, the others locked; measured keys exist.
- Choice tasks: exactly one right option, distractors wrong, feedback right.
- Net-force impulse and surface force (larger by the weight) are kept apart in theory, misconception and check 3; conditions (constant force, area for varying force, neglected forces) are stated.
- Figures: arrows 144/144/72 px for 9.0/9.0/−4.5; force curves 80:20 N, 1:4 in time; mean at 0.64 of the peak; Δp twice p₀; triangle 900 N, 12 ms.
- Exit ticket, summary and scope agree with the theory and FY4's central contents.
