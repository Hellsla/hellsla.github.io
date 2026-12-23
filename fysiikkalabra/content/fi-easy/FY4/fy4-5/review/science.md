VERDICT: PASS
CONTENT-HASH: 1d960db08c84f55e

## Blocking

## Polish
- lesson.md, the same sentence as fi lesson.md:78 — says every exam asks for this, but only some exams were checked — "yleensä" or "näissä kokeissa".
- inquiry.json, simulation instructions — "vetämällä sen kärkeä": in a push the grip is at the tail — "nuolen vapaata päätä".
- Simulation, model box — it does not say that the moving ground stops speeding up at 12 m/s and the v arrow stops growing at about 5.5 m/s while the printed v goes on — add one sentence.

## Checked
- Full review: lesson, inquiry, exit ticket, sim-spec and sim.js read. Numbers compared with the Finnish version: no differences.
- Own script: example a = 2.96 m/s², N = 71.8 N. Transfer tasks and checks: 4.89, 22.6, 51.2, 52.0 and 147.7 N; the mistake values match their feedback. All agree.
- Experiments: N = 196.2/146.2/109.6 N (pull) and 196.2/246.2/282.8 N (push); a = 5.0/4.33/2.5 m/s². Only the angle varies, and simState gives these keys.
- Condition: at the largest setting (150 N, 80°, 20 kg) N = 48.5 N > 0, so the box never lifts off.
- The simulation was judged from its code, not run. Its build mode rejects a "force of motion", friction on the smooth floor and wrong directions or lengths.
- Predictions, options and checks: exactly one is correct in each, and the feedback is right.
- Figures viewed: the pictures of hero, tilanne, suunnat and komponentit, and the drawings of figures.py. Forces, contact points and directions are right; each wrong option shows the error its task means.
- Solution diagrams rendered from their specs: they agree with the motion, and components are dashed.
- No screenshots of the finished page were opened.
- Hash the same at the start and the end.
