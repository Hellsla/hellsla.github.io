VERDICT: PASS
CONTENT-HASH: c4f456385a4180cb

## Blocking

## Polish
- lesson.md:80 — "Joka kokeessa vaaditaan samaa" speaks of every exam, but the evidence is five checked exams — "Näissä kokeissa" or "yleensä".
- inquiry.json:123 — "vetämällä sen kärkeä": when the sled is pushed, the grip is at the tail of the arrow — "nuolen vapaata päätä".
- inquiry.json:124 — the model box does not say that the run stops at 12 m/s, although the readout still shows a > 0 — add "Ajo pysähtyy, kun nopeus on 12 m/s".
- sim.js, `situation()` — the v arrow stops growing at about 5.5 m/s (80 px limit), while v rises to 12 m/s; the code comment says both stop at VMAX — scale the arrow to 12 m/s.

## Checked
- Full review: lesson, inquiry, exit ticket, lesson-answers.py, sim-spec and sim.js read; hash the same at start and end.
- Own script, worked example: a = 2.96 m/s², N = 71.8 N, T_x = 65.5 N, T_y = 45.9 N, G = 118 N, 5.5 m/s² without friction. All agree.
- Own script, inquiry: 4.89 N, 22.62 N, 51.22 N, 52.0 N and 147.7 N; every common-mistake value matches its feedback.
- Simulation run in the preview at 0°, 30° and 60°: N = 196.2/146.2/109.6 N (pull), 196.2/246.2/282.8 N (push); a = 5.0/4.33/2.5 m/s²; ΣF_y = 0. The experiments' measured keys agree, and only the angle varies.
- Changed run: v rises at a, the run stops at 12 m/s, and Käynnistä then starts again from zero.
- Build mode: an empty diagram fails all three criteria; three right forces in their starting directions pass only "voimat". The rest of the check was judged from code.
- Limit: at 150 N, 80° and 20 kg N = 48.5 N > 0, so the sled never leaves the ice.
- Figures viewed: hero, tilanne, suunnat, komponentit, virhe, the four tukivoima options and the four lift options. Forces, directions, contact points and relative lengths are right; each wrong option shows its intended error. Worked-example arrows are to scale (1.15 px/N, 35°).
- Predictions, checks and choices: exactly one correct option each, feedback physics right. Glide option figures and malli-tyonto judged from their descriptions or code, not viewed.
- Theory, summary, model answers, rubric and exit ticket agree; content stays inside FY4 scope.
