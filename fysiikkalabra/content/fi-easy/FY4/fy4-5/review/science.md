VERDICT: PASS
CONTENT-HASH: 1d960db08c84f55e

## Blocking

## Polish
- lesson.md:80 — (carried over) "Joka kokeessa vaaditaan samaa" says every exam asks for this, but only some exams were checked — "yleensä" or "näissä kokeissa".
- inquiry.json:123 — (carried over) "vetämällä sen kärkeä": in a push the grip is at the tail — "nuolen vapaata päätä".
- Simulation, model box — (carried over, not looked up again) it does not say that the moving ground stops speeding up at 12 m/s and the v arrow stops growing at about 5.5 m/s while the printed v goes on — add one sentence.

## Checked
- Delta empty: the hash equals the one passed, and the packet's diff has no lines. Nothing in the lesson was re-reviewed or recomputed this round.
- The quoted wordings at lesson.md:80 and inquiry.json:123 are still on disk.
- (earlier review) Full review: lesson, inquiry, exit ticket, sim-spec and sim.js read. Numbers compared with the Finnish version: no differences.
- (earlier review) Own script: example a = 2.96 m/s², N = 71.8 N. Transfer tasks and checks: 4.89, 22.6, 51.2, 52.0 and 147.7 N; the mistake values match their feedback. All agree.
- (earlier review) Experiments: N = 196.2/146.2/109.6 N (pull) and 196.2/246.2/282.8 N (push); a = 5.0/4.33/2.5 m/s². Only the angle varies, and simState gives these keys.
- (earlier review) Condition: at the largest setting (150 N, 80°, 20 kg) N = 48.5 N > 0, so the box never lifts off.
- (earlier review) The simulation was judged from its code, not run. Its build mode rejects a "force of motion", friction on the smooth floor and wrong directions or lengths.
- (earlier review) Predictions, options and checks: exactly one is correct in each, and the feedback is right.
- (earlier review) Figures viewed: the pictures of hero, tilanne, suunnat and komponentit, and the drawings of figures.py. Forces, contact points and directions are right; each wrong option shows the error its task means.
- (earlier review) Solution diagrams rendered from their specs: they agree with the motion, and components are dashed.
