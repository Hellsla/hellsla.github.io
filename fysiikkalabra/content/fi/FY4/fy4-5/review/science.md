VERDICT: PASS
CONTENT-HASH: e0c25316069c569c

## Blocking

## Polish
- lessons/FY4/fy4-5/figures.py:20–22 and 52–56, `hero` — the docstring, the aria text and the drawing still show the old idea (standing sled deep, pulled sled shallow), which the published picture no longer does — bring them into line with the new picture, so that a redraw does not bring the old one back.
- lesson.md:78, "joka kokeessa vaaditaan samaa" — only five exams were checked — "näissä kokeissa" or "yleensä".
- assets/sims/fy4/fy4-5/sim.js, draw/situation — the drawn ground stops speeding up at 12 m/s and the v arrow stops growing at 5,5 m/s while the v readout goes on rising; the model box does not say so — add one sentence to `model` in inquiry.json.
- lessons/FY4/fy4-5/figures.py, `_glide` and `_angled` — the option diagrams of kertaus and pred-1 draw the ice surface, though the lesson says a voimakuvio holds only the object and its forces — leave out `ground()`.

## Checked
- Hero picture (the new webp itself; the capture fig-1-390 is from before the change): two identical sleds equally deep in the snow, the rope straight and slanting up from the sled's front to the child's hand. It no longer suggests how the pull changes the sinking.
- Hero aria texts in fi, en and fi-easy say what the picture shows, with no depth claim; the lesson text has no reference to the depth or the track.
- The changed sim test: m = 20 kg is a real option, a = 100 N / 20 kg = 5,0 m/s², so v > 13 m/s after 2,6 s, well inside the 8 s limit.
- test_sims.py fy4-5 run on the preview after the change: 31 assertions pass, the sweeps pass in all three languages.
- Diff since round 2: only the picture, the three aria texts and that test; sim.js and inquiry.json unchanged.
- Recomputed in one script: the example (2,96 m/s², 71,8 N, 45,9 N, 5,5 m/s²), exp-1, aineisto, siirto, check-2, check-3 and the mistake values; all agree.
- F sin α ≤ 148 N < 196 N: the sled stays on the ice, as the model box says.
- Text, options, feedback, model answers and exit ticket reread in the packet: one right option each, consistent with the theory.
- Hash the same at the start and the end.
