VERDICT: FAIL
CONTENT-HASH: f316b0572766dca4

## Blocking
- A — inquiry.json:326 and :328 (`koe-maa`) — step 8 and the first criterion ("calculated from each measurement") require B_h from every measurement, but the model answer gives only one value from the slope of a graph that the task never asks for. The model answer fails its own criterion, and the student cannot check the values. — Add a B_h row to the example table (13.7, 14.8, 14.5, 14.5 µT; to two figures 14, 15, 14, 15 µT, using the unrounded 14.49 and 14.53) and keep the slope as a way to combine them.
- B — inquiry.json:326 (`koe-maa`) — "by about $4\,\%$" for the return wire at 50 cm holds only for r = 2.0 cm. The ratio is r : 50 cm, and the task lets the student vary r: at r = 8 cm it is up to 16 %. It is also an upper limit, because the effect on the needle depends on where the return wire lies. — State the condition: "when $r = 2.0\,\text{cm}$, by at most about $4\,\%$", and more at a larger r.

## Polish
- inquiry.json:326 — the model answer covers only the choice "vary I" — add one sentence: if r is varied, tan θ is plotted against 1/r.
- inquiry.json:322 — no range is given for r; the long-wire formula is 2 % high at 4 cm and 7 % high at 8 cm for a 40 cm wire — suggest r of about 2–5 cm.

## Checked
- Geometry: wire north–south above the needle, so its field at the needle is horizontal and perpendicular to B_h; tan θ = B/B_h is right.
- Own fit through the origin: k = 0.688 1/A, B_h = 14.5 µT, rounds to 15 µT.
- 14 µT agrees with the value in chapter fy7-1; angles from 14 µT match the example data within about 2°.
- 1 mm of 2.0 cm is 5 %; a 1° error gives 4 % at 30° and 60°, 3.5 % at 45°, 10 % at 10°, so the best range is right.
- Limits 6 V, 2 A, current limiter and short switching times are physically sound.
- lesson-answers.py additions compute the same quantities; its 4 % uses r = 2.0 cm.
- Hash identical at the start and the end.
