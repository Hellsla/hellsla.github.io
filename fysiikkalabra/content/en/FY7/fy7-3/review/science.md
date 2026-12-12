VERDICT: FAIL
CONTENT-HASH: 0469a0deb989be33

## Blocking
- lessons/FY7/fy7-3/figures.py `_opt_axis` (inquiry.json Prediction 2, the correct option's figure `fy7-3/opt-axis-half`) — A: the curve is 1 + (e − 1)x², so the field drops steadily from the centre: B/B_centre = 0.97 at a quarter, 0.875 halfway and 0.72 at three quarters of the way to the end. The lesson's own model (lesson-answers.py `axis`, R = 2.0 cm, l = 20 cm, the values the student records in koe-2 before the reveal) gives 0.996, 0.979 and 0.905, and the field falls to 0.507 only in the last few centimetres. The confirmed answer's picture therefore shows the field inside the coil as not uniform, which contradicts lesson.md:38 and 207 ("almost uniform inside"), this option's own feedback text, and the koe-2 data. It also makes the "flat" distractor look like the only uniform profile. The alt text "laskee tasaisesti" repeats the error. — Fix: draw every curve as 1 + (e − 1)·g(x), with g(x) = (1 − b(x)) / (1 − b(1)), where b(x) is the model's B(x)/B(0) for the 20 cm coil. Then each curve is flat over the middle and bends near the end to its value (1, 0.5, 0.05, 1.4). Change the descriptions to "pysyy lähes vakiona keskiosassa ja muuttuu pään lähellä arvoon …".

## Polish

## Checked
- Prediction 2 texts, the correct flag and the feedback are unchanged. Recomputed with my own finite-coil formula: 2.46 mT at the centre, 1.25 mT at the end (ratio 0.507), 0.363 mT 2 cm beyond the end. All right; only the figure shape is at fault.
- The end values of the option curves (1, 0.5, 0.05, 1.4) each match their option text, and exactly one option is right.
- Check 1 figures (`_opt_wire`): seen from above, a current up (out of the page) gives an anticlockwise field. The ccw needle angle is a + π/2 (at the east compass, N points north), so opt-wire-ccw is the one correct figure. The cw, radial and all-north figures show exactly the errors their feedback names. The prompt's condition (wire field much stronger than the Earth's) justifies ignoring the Earth's field.
- No option figure reveals the verdict beyond its own option.
- Hash the same at start and end.
