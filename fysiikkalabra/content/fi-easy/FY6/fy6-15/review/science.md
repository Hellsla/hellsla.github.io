VERDICT: FAIL
CONTENT-HASH: b2c9c5d17f87c9e6

## Blocking
- content/fi-easy/FY6/fy6-15/inquiry.json:178 (johtopaatos `model`) — A, internal inconsistency made by this change: the model answer no longer meets its own criterion 2 ("sulake suojaa johtoa ylikuumenemiselta"), nor answers the prompt's question why the fuse trips and the title's question what protects the cable. The only sentence on it was deleted. The student uses the model for self-assessment — fix: keep the new sentence and add "Sulake suojaa johtoa ylikuumenemiselta: se katkaisee ylivirran, sitä nopeammin mitä suurempi ylivirta on. Pieni ylivirta voi kestää pitkään."
- content/fi-easy/FY6/fy6-15/lesson.md:12 — A, wrong definition: "Nimellisvirta on suurin virta, jonka sulake saa päästää läpi." A fuse passes more than its rated current, and the worked example now says that at 20 A a 16 A fuse may not act at all — fix: "Nimellisvirta on suurin virta, jonka sulake kestää jatkuvasti laukeamatta."

## Polish
- inquiry.json:178 — "kymmeniä milliampeereja, eli sadasosa sulakkeen nimellisvirrasta": 30–50 mA is 1/330–1/200 of 10 A — "alle sadasosa".

## Checked
- Full review: lesson.md, inquiry.json, lesson-answers.py, exit-ticket.json, figures.
- Recomputed in one script and agreeing: 13.9 A, 22.6 A, 230/11.5/1.15 mA, 19.6 A, 12.6 A, 7.8 A, 131 W and its mistakes (8.87, 45.4, 88 167), 2.56 times, 2300 W and 3680 W.
- Worked example: 19.6 A is 1.2 times 16 A, so "vasta pitkän ajan kuluttua tai ei lainkaan" is right.
- Class III mark: a diamond with III in the generator and the before/after image; it matches the text, the option feedback and the class figure.
- Fault-current path, TN condition, RCD principle and its line–neutral limit, step voltage, the bird, dielectric strength with the uniform-field condition: right.
- Choice items: exactly one correct option each, and the distractor feedback is right.
- Effect thresholds are the same in the table, figure and texts, and marked indicative.
- P = UI is limited to devices in phase; scope fits FY6.
- Hash read at the start and at the end: unchanged.
